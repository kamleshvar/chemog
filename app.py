"""chemog — a Flask-powered ebook for Class XII chemistry.

Run locally:
    python app.py
    # or: flask --app app run --debug

Rebuild the downloadable PDFs (needs Playwright + Chromium):
    flask --app app build-pdfs
"""

from __future__ import annotations

import os

from flask import Flask, abort, render_template, send_from_directory
from markupsafe import Markup

from content import (
    CHAPTERS,
    KINDS,
    PAPERS,
    PRACTICE_BANK,
    SITE,
    FORMULA_SHEET,
    get_chapter,
)
from content.helpers import math_filter

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DOWNLOAD_DIR = os.path.join(BASE_DIR, "static", "downloads")


def pdf_name(kind: str, chapter: dict | None = None) -> str:
    if kind == "book":
        return "chemog-full-book.pdf"
    return f"chemog-ch-{chapter['number']:02d}-{chapter['slug']}.pdf"


def _attach_pdfs() -> None:
    for ch in CHAPTERS:
        name = pdf_name("chapter", ch)
        ch["pdf"] = f"/downloads/{name}"
        ch["pdf_name"] = name
        ch["pdf_ready"] = os.path.exists(os.path.join(DOWNLOAD_DIR, name))
    SITE["pdf_book"] = "/downloads/chemog-full-book.pdf"
    SITE["pdf_book_ready"] = os.path.exists(os.path.join(DOWNLOAD_DIR, "chemog-full-book.pdf"))


_attach_pdfs()


def create_app() -> Flask:
    app = Flask(__name__)
    app.jinja_env.filters["math"] = math_filter
    app.jinja_env.trim_blocks = True
    app.jinja_env.lstrip_blocks = True

    @app.context_processor
    def inject_globals():
        return {
            "site": SITE,
            "chapters": CHAPTERS,
            "papers": PAPERS,
            "kinds": KINDS,
            "stats": _stats(),
            "feature_count": len(SITE["features"]),
        }

    # ------------------------------------------------------------------ pages
    @app.get("/")
    def index():
        return render_template("index.html", page="home", stats=_stats())

    @app.get("/chapters/<slug>")
    def chapter_page(slug: str):
        ch = get_chapter(slug)
        if ch is None:
            abort(404)
        return render_template("chapter.html", page="chapter", ch=ch)

    @app.get("/practice")
    def practice_page():
        return render_template(
            "practice.html", page="practice", bank=PRACTICE_BANK, stats=_stats()
        )

    @app.get("/papers")
    def papers_page():
        return render_template("papers.html", page="papers", stats=_stats())

    @app.get("/formula-sheet")
    def formula_page():
        return render_template(
            "formulas.html", page="formulas", sheet=FORMULA_SHEET, stats=_stats()
        )

    # ------------------------------------------------------------------ print views (used for PDFs)
    @app.get("/print/chapter/<slug>")
    def print_chapter(slug: str):
        ch = get_chapter(slug)
        if ch is None:
            abort(404)
        return render_template("print/chapter.html", ch=ch, base="/")

    @app.get("/print/book")
    def print_book():
        return render_template("print/book.html", sheet=FORMULA_SHEET, base="/")

    # ------------------------------------------------------------------ files & health
    @app.get("/downloads/<path:filename>")
    def downloads(filename: str):
        return send_from_directory(DOWNLOAD_DIR, filename, as_attachment=False)

    @app.get("/healthz")
    def healthz():
        return {"status": "ok", "chapters": len(CHAPTERS)}

    @app.errorhandler(404)
    def not_found(_err):
        return render_template("404.html", page="404"), 404

    # ------------------------------------------------------------------ CLI: build PDFs
    @app.cli.command("build-pdfs")
    def build_pdfs_command():
        """Render every chapter PDF and the full book into static/downloads/."""
        from scripts.build_pdfs import build_all

        _attach_pdfs()
        written = build_all(app)
        for path in written:
            print("wrote", os.path.relpath(path, BASE_DIR), f"({os.path.getsize(path) // 1024} KB)")
        print(f"done: {len(written)} PDFs")

    return app


def _stats() -> dict:
    questions = PRACTICE_BANK["count"]
    formulas = sum(len(c["formulas"]) for c in FORMULA_SHEET)
    figures = sum(c["stats"]["figures"] for c in CHAPTERS)
    return {
        "chapters": len(CHAPTERS),
        "questions": questions,
        "papers": len(PAPERS),
        "formulas": formulas,
        "figures": figures,
    }


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=True)
