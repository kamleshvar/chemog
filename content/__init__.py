"""chemog content package: chapters, sample papers and site copy.

Chapters are plain Python dicts under ``content/chapters/``. Importing this
package loads and enriches them (numbering figures, examples, checks, pulling
out the formula sheet, linking prev/next).
"""

from __future__ import annotations

import copy
import importlib

from .site import SITE

_CHAPTER_MODULES = [
    "c01_solutions",
    "c02_electrochemistry",
    "c03_chemical_kinetics",
    "c04_d_and_f_block",
    "c05_coordination_compounds",
    "c06_haloalkanes_and_haloarenes",
    "c07_alcohols_phenols_ethers",
    "c08_aldehydes_ketones_acids",
    "c09_amines",
    "c10_biomolecules",
]

KINDS = {
    "mcq": {"label": "Multiple choice", "short": "MCQ", "marks": 1},
    "ar": {"label": "Assertion & reason", "short": "A–R", "marks": 1},
    "vsa": {"label": "Very short answer", "short": "VSA", "marks": 2},
    "sa": {"label": "Short answer", "short": "SA", "marks": 3},
    "la": {"label": "Long answer", "short": "LA", "marks": 5},
    "cb": {"label": "Case-based", "short": "Case", "marks": 4},
}

AR_OPTIONS = [
    "Both A and R are true and R is the correct explanation of A.",
    "Both A and R are true but R is not the correct explanation of A.",
    "A is true but R is false.",
    "A is false but R is true.",
]


def _enrich(ch: dict) -> dict:
    """Deep-copy a chapter and attach display numbering and derived data."""
    ch = copy.deepcopy(ch)
    n = ch["number"]
    figs = exs = checks = recalls = 0
    formulas: list[dict] = []
    blocks_all: list[dict] = []

    for sec in ch["sections"]:
        for b in sec["blocks"]:
            b["sec"] = sec["id"]
            blocks_all.append(b)
            t = b["t"]
            if t == "fig":
                figs += 1
                b["num"] = f"{n}.{figs}"
            elif t == "ex":
                exs += 1
                b["num"] = f"{n}.{exs}"
            elif t == "check":
                checks += 1
                b["num"] = f"{n}.{checks}"
            elif t == "recall":
                recalls += 1
                b["num"] = f"{n}.{recalls}"
            elif t == "formula":
                formulas.append(
                    {
                        "tex": b["tex"],
                        "note": b.get("note", ""),
                        "kicker": sec.get("kicker", ""),
                        "sec": sec["title"],
                        "sec_id": sec["id"],
                        "chapter": ch["title"],
                        "slug": ch["slug"],
                        "number": n,
                        "accent": ch["accent"],
                    }
                )
    ch["formulas"] = formulas
    ch.setdefault("unit_label", "Chapter")
    ch["stats"] = {
        "sections": len(ch["sections"]),
        "figures": figs,
        "examples": exs,
        "checks": checks,
    }
    ch["check_blocks"] = [b for b in blocks_all if b["t"] == "check"]

    # Normalise the question bank and give every question a stable id.
    bank = ch.get("bank", {})
    norm: dict[str, list[dict]] = {k: [] for k in KINDS}
    seq = 0
    for kind in KINDS:
        for item in bank.get(kind, []):
            seq += 1
            it = dict(item)
            it["kind"] = kind
            it["chapter"] = ch["slug"]
            it["chapter_title"] = ch["title"]
            it["chapter_number"] = n
            it["accent"] = ch["accent"]
            it["id"] = f"{ch['slug']}-{kind}-{len(norm[kind]) + 1}"
            it["seq"] = seq
            if kind == "ar":
                it.setdefault("opts", AR_OPTIONS)
            if kind == "cb":
                it["marks"] = sum(p.get("m", 1) for p in it["parts"])
                it["label"] = "Case-based"
            else:
                it["marks"] = KINDS[kind]["marks"]
                it["label"] = KINDS[kind]["label"]
            it["short"] = KINDS[kind]["short"]
            norm[kind].append(it)
    ch["bank"] = norm
    ch["bank_count"] = seq
    ch["bank_marks"] = sum(
        q["marks"] for kind in norm for q in norm[kind]
    )
    return ch


def _load_chapters() -> list[dict]:
    chapters = []
    for mod_name in _CHAPTER_MODULES:
        try:
            mod = importlib.import_module(f"{__name__}.chapters.{mod_name}")
        except ModuleNotFoundError:
            continue
        chapters.append(_enrich(mod.CHAPTER))
    chapters.sort(key=lambda c: c["number"])
    for i, ch in enumerate(chapters):
        ch["prev"] = chapters[i - 1] if i > 0 else None
        ch["next"] = chapters[i + 1] if i + 1 < len(chapters) else None
    return chapters


CHAPTERS: list[dict] = _load_chapters()
BY_SLUG: dict[str, dict] = {c["slug"]: c for c in CHAPTERS}


def get_chapter(slug: str) -> dict | None:
    return BY_SLUG.get(slug)


# --- formula sheet & practice bank are derived from the chapters themselves ---
FORMULA_SHEET = [
    {"chapter": c["title"], "slug": c["slug"], "number": c["number"], "accent": c["accent"],
     "formulas": c["formulas"]}
    for c in CHAPTERS
    if c["formulas"]
]

PRACTICE_BANK = {
    "questions": [q for c in CHAPTERS for kind in KINDS for q in c["bank"][kind]],
    "count": sum(c["bank_count"] for c in CHAPTERS),
    "marks": sum(c["bank_marks"] for c in CHAPTERS),
}

# Sample papers reference questions that already live in the chapter banks, so
# the practice section, the papers and every PDF stay in sync automatically.
from .papers import build_papers  # noqa: E402

PAPERS: list[dict] = build_papers(CHAPTERS)


def get_papers() -> list[dict]:
    return PAPERS
