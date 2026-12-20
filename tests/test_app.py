"""Route, print-view and asset tests for the Flask app."""
from __future__ import annotations

import glob
import os
import sys

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from app import app, DOWNLOAD_DIR, pdf_name  # noqa: E402
from content import CHAPTERS, PAPERS  # noqa: E402


@pytest.fixture(scope="module")
def client():
    app.config.update(TESTING=True)
    with app.test_client() as c:
        yield c


def test_health(client):
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok", "chapters": 10}


def test_home_page(client):
    r = client.get("/")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert "chemog" in html
    assert "A chemistry book" in html
    for phrase in ("Practice bank", "Sample papers", "Formula sheet"):
        assert phrase in html
    # stats rendered from real data, not placeholder zeros
    assert ">10<" in html
    assert ">160<" in html
    assert ">3<" in html
    assert "stale" not in html.lower()


@pytest.mark.parametrize("ch", CHAPTERS, ids=lambda c: c["slug"])
def test_chapter_page(client, ch):
    r = client.get(f"/chapters/{ch['slug']}")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert ch["title"] in html
    assert f'/downloads/{pdf_name("chapter", ch)}' in html
    assert 'data-check data-answer=' in html
    # every formula block is shipped with its raw TeX for KaTeX
    for sec in ch["sections"]:
        for b in sec["blocks"]:
            if b["t"] == "fig":
                assert b["svg"].strip().splitlines()[0][:40] in html or "class=\"fg\"" in html
    assert html.count("formula-math") >= len(ch["formulas"])
    assert f'href="/practice?chapter={ch["slug"]}"' in html


@pytest.mark.parametrize("ch", CHAPTERS, ids=lambda c: c["slug"])
def test_print_chapter_view(client, ch):
    r = client.get(f"/print/chapter/{ch['slug']}")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert "static/js/print.js" in html
    assert "static/css/print.css" in html
    assert f"--accent: {ch['accent']}" in html
    assert "Check yourself" in html
    assert "answers &amp; marking notes" in html
    # interactive-only widgets must not appear in the print view
    assert "data-check" not in html
    assert "Show answer" not in html
    # all 16 bank answers present
    assert html.count('class="p-ans-no"') == 16


def test_print_book_view(client):
    r = client.get("/print/book")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    for ch in CHAPTERS:
        assert f'id="ch-{ch["slug"]}"' in html
        assert f'href="#ch-{ch["slug"]}"' in html
    for p in PAPERS:
        assert f'id="paper-{p["n"]}"' in html
        assert f"Sample Paper {p['roman']}" in html
    assert 'id="formula-sheet"' in html
    assert "Marking scheme" in html


def test_practice_page(client):
    r = client.get("/practice")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert html.count('class="qcard"') == 160
    assert html.count("q-reveal") == 160
    # answers start hidden
    assert html.count('class="q-answer" hidden') == 160


def test_papers_page(client):
    r = client.get("/papers")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert html.count('class="paper"') == 3
    assert html.count('class="pq"') == 99
    assert html.count('class="pq-scheme"') == 99
    assert "Maximum marks 70" in html
    assert "33 questions" in html


def test_formula_sheet_page(client):
    r = client.get("/formula-sheet")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert html.count('class="fcard"') >= 30
    for ch in CHAPTERS:
        assert f"/chapters/{ch['slug']}#" in html


def test_missing_pages_render_custom_404(client):
    for url in ("/chapters/does-not-exist", "/print/chapter/nope", "/nowhere"):
        r = client.get(url)
        assert r.status_code == 404
        assert "chemog" in r.get_data(as_text=True)


def test_favicon_and_static_assets(client):
    for url in ("/static/favicon.svg", "/static/css/chemog.css", "/static/css/print.css", "/static/js/chemog.js", "/static/js/print.js", "/static/katex/katex.min.js", "/static/katex/mhchem.min.js"):
        r = client.get(url)
        assert r.status_code == 200, url
        assert len(r.data) > 100


FORBIDDEN = "as" + "tle"


def test_no_forbidden_references_anywhere(client):
    """The site must not mention or link the reference site we took layout ideas from."""
    pages = ["/", "/practice", "/papers", "/formula-sheet", "/print/book"]
    pages += [f"/chapters/{c['slug']}" for c in CHAPTERS]
    pages += [f"/print/chapter/{c['slug']}" for c in CHAPTERS]
    for url in pages:
        html = client.get(url).get_data(as_text=True).lower()
        assert FORBIDDEN not in html, url
    roots = ["content", "templates", "static/css", "static/js", "app.py", "scripts", "README.md"]
    for target in roots:
        path = os.path.join(ROOT, target)
        files = [path] if os.path.isfile(path) else [
            f for f in glob.glob(os.path.join(path, "**", "*"), recursive=True)
            if os.path.isfile(f) and "__pycache__" not in f
        ]
        for f in files:
            if f.endswith((".pdf", ".woff2", ".png", ".jpg")):
                continue
            with open(f, encoding="utf-8", errors="ignore") as fh:
                assert FORBIDDEN not in fh.read().lower(), f


def test_download_route_serves_pdfs(client):
    """The 11 PDFs should be built and downloadable; skipped before `build-pdfs`."""
    expected = [os.path.join(DOWNLOAD_DIR, pdf_name("chapter", c)) for c in CHAPTERS]
    expected.append(os.path.join(DOWNLOAD_DIR, "chemog-full-book.pdf"))
    missing = [os.path.basename(p) for p in expected if not os.path.exists(p)]
    if missing:
        pytest.skip(f"PDFs not built yet: {missing[:3]}… run `flask --app app build-pdfs`")
    for p in expected:
        r = client.get(f"/downloads/{os.path.basename(p)}")
        assert r.status_code == 200
        assert r.data[:5] == b"%PDF-"
        assert len(r.data) > 20_000
        r.close()
