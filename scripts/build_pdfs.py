"""Render the print views to PDF with Playwright + Chromium.

The print routes are ordinary Flask pages that load the same stylesheet and
content as the website, typeset KaTeX with ``static/js/print.js`` and set
``data-katex-done="1"`` on <html> when every formula has been laid out. This
script serves the app on a temporary local port, opens each print route in a
headless browser and prints it to A4 with page numbers in the footer.

Usage:
    flask --app app build-pdfs                # everything
    flask --app app build-pdfs --only book    # just the full book
    flask --app app build-pdfs --only solutions
    python scripts/build_pdfs.py [--only ...] # same, without the Flask CLI
"""

from __future__ import annotations

import argparse
import os
import sys
import threading
import time

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# Page geometry (millimetres). Margins live here rather than in @page so the
# header/footer templates have room to render.
MARGIN = {"top": "16mm", "bottom": "18mm", "left": "0mm", "right": "0mm"}

FOOTER = """
<div style="width:100%;font-family:Arial,Helvetica,sans-serif;font-size:7.5pt;color:#5f7189;
            padding:0 15mm;display:flex;justify-content:space-between;align-items:center;">
  <span style="letter-spacing:0.02em;">chemog · Class XII chemistry · read properly</span>
  <span>page <span class="pageNumber"></span> of <span class="totalPages"></span></span>
</div>
"""
HEADER = '<div style="display:none"></div>'


def _jobs(app, only: str | None):
    """Yield (pdf path, url path) for each document to print."""
    from app import CHAPTERS, DOWNLOAD_DIR, pdf_name

    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    want = (only or "").strip().lower()
    for ch in CHAPTERS:
        if want in ("book",):
            continue
        if want and want not in ("all", ch["slug"], f"{ch['number']:02d}", f"{ch['number']:02d}-{ch['slug']}"):
            continue
        yield os.path.join(DOWNLOAD_DIR, pdf_name("chapter", ch)), f"/print/chapter/{ch['slug']}"
    if want in ("", "all", "book"):
        yield os.path.join(DOWNLOAD_DIR, pdf_name("book")), "/print/book"


def build_all(app, only: str | None = None, base_url: str | None = None) -> list[str]:
    """Print the chapters (and full book) to ``static/downloads``; return paths written."""
    from playwright.sync_api import sync_playwright
    from werkzeug.serving import make_server

    jobs = list(_jobs(app, only))
    if not jobs:
        return []

    server = None
    if base_url is None:
        server = make_server("127.0.0.1", 0, app, threaded=True)
        base_url = f"http://127.0.0.1:{server.server_port}"
        threading.Thread(target=server.serve_forever, daemon=True).start()
        time.sleep(0.2)

    written: list[str] = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            context = browser.new_context(viewport={"width": 1180, "height": 1600})
            page = context.new_page()
            for path, url in jobs:
                started = time.time()
                page.goto(base_url + url, wait_until="networkidle", timeout=120_000)
                page.wait_for_selector('html[data-katex-done="1"]', timeout=120_000)
                page.evaluate("() => document.fonts.ready.then(() => true)")
                page.emulate_media(media="print")
                kwargs = dict(
                    path=path,
                    format="A4",
                    print_background=True,
                    display_header_footer=True,
                    header_template=HEADER,
                    footer_template=FOOTER,
                    margin=MARGIN,
                    prefer_css_page_size=False,
                )
                try:
                    page.pdf(outline=True, tagged=True, **kwargs)
                except TypeError:  # older Playwright without outline/tagged
                    page.pdf(**kwargs)
                written.append(path)
                kb = os.path.getsize(path) // 1024
                print(f"  {os.path.basename(path)}  {kb} KB  ({time.time() - started:.1f}s)", flush=True)
            browser.close()
    finally:
        if server is not None:
            server.shutdown()
            server.server_close()
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the chemog PDFs.")
    parser.add_argument("--only", default="all", help="'book', a chapter slug or number, or 'all' (default)")
    parser.add_argument("--base-url", default=None, help="use an already-running server instead of starting one")
    args = parser.parse_args(argv)

    from app import app

    written = build_all(app, only=args.only, base_url=args.base_url)
    print(f"done: {len(written)} PDF(s)")
    return 0 if written else 1


if __name__ == "__main__":
    raise SystemExit(main())
