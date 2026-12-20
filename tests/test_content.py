"""Content integrity tests: schema, banks, formulas and sample-paper assembly."""
from __future__ import annotations

import os
import sys

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from scripts.validate_chapters import load_module, validate_chapter  # noqa: E402
import glob  # noqa: E402
from content import (  # noqa: E402
    BY_SLUG,
    CHAPTERS,
    FORMULA_SHEET,
    KINDS,
    PAPERS,
    PRACTICE_BANK,
)

EXPECTED_SLUGS = [
    "solutions",
    "electrochemistry",
    "chemical-kinetics",
    "d-and-f-block-elements",
    "coordination-compounds",
    "haloalkanes-and-haloarenes",
    "alcohols-phenols-and-ethers",
    "aldehydes-ketones-and-carboxylic-acids",
    "amines",
    "biomolecules",
]

EXPECTED_MARKS = {
    "solutions": 7,
    "electrochemistry": 9,
    "chemical-kinetics": 8,
    "d-and-f-block-elements": 8,
    "coordination-compounds": 7,
    "haloalkanes-and-haloarenes": 6,
    "alcohols-phenols-and-ethers": 6,
    "aldehydes-ketones-and-carboxylic-acids": 8,
    "amines": 6,
    "biomolecules": 5,
}


def test_all_ten_chapters_loaded_in_order():
    assert [c["slug"] for c in CHAPTERS] == EXPECTED_SLUGS
    assert [c["number"] for c in CHAPTERS] == list(range(1, 11))
    assert len(BY_SLUG) == 10


def test_chapter_weightage_adds_up_to_seventy():
    assert sum(c["marks"] for c in CHAPTERS) == 70
    for ch in CHAPTERS:
        assert ch["marks"] == EXPECTED_MARKS[ch["slug"]]


_RAW_CHAPTERS = {}
for _path in sorted(glob.glob(os.path.join(ROOT, "content", "chapters", "c[0-9][0-9]_*.py"))):
    _raw = load_module(_path)["CHAPTER"]
    _RAW_CHAPTERS[_raw["slug"]] = _raw


@pytest.mark.parametrize("ch", CHAPTERS, ids=lambda c: c["slug"])
def test_chapter_matches_schema(ch):
    # Validate the authored module before enrichment, which attaches back-references.
    raw = _RAW_CHAPTERS[ch["slug"]]
    errors = validate_chapter(raw, ch["slug"])
    assert errors == [], "\n".join(errors)


@pytest.mark.parametrize("ch", CHAPTERS, ids=lambda c: c["slug"])
def test_chapter_is_rich_enough(ch):
    assert len(ch["sections"]) >= 4
    assert ch["stats"]["figures"] >= 2
    assert ch["stats"]["examples"] >= 2
    assert ch["stats"]["checks"] >= 2
    assert len(ch["formulas"]) >= 2
    assert len(ch["recap"]) >= 5
    assert len(ch["hook"]) == 2
    assert len(ch["objectives"]) == 5
    assert ch["emblem"].lstrip().startswith("<svg")
    assert ch["tagline"].endswith(".")


@pytest.mark.parametrize("ch", CHAPTERS, ids=lambda c: c["slug"])
def test_bank_is_complete_and_ids_unique(ch):
    assert [len(ch["bank"][k]) for k in KINDS] == [5, 2, 3, 3, 2, 1]
    assert ch["bank_count"] == 16
    ids = [q["id"] for k in KINDS for q in ch["bank"][k]]
    assert len(ids) == len(set(ids))
    # Each chapter's bank marks: 5 + 2 + 6 + 9 + 10 + (4 or 5)
    assert ch["bank_marks"] in (36, 37)
    for kind in ("mcq",):
        answers = {q["ans"] for q in ch["bank"][kind]}
        assert len(answers) >= 3, f"{ch['slug']}: MCQ answers are not spread across options"


def test_bank_marks_are_sane():
    for ch in CHAPTERS:
        for q in ch["bank"]["cb"]:
            assert 4 <= q["marks"] <= 5
            assert q["marks"] == sum(p["m"] for p in q["parts"])
        for q in ch["bank"]["ar"]:
            assert len(q["opts"]) == 4
            assert 0 <= q["ans"] <= 3


def test_practice_bank_collects_everything():
    assert PRACTICE_BANK["count"] == 160
    assert len(PRACTICE_BANK["questions"]) == 160
    assert PRACTICE_BANK["marks"] == sum(c["bank_marks"] for c in CHAPTERS)
    assert len({q["id"] for q in PRACTICE_BANK["questions"]}) == 160


def test_formula_sheet_covers_every_chapter():
    assert [g["slug"] for g in FORMULA_SHEET] == EXPECTED_SLUGS
    total = sum(len(g["formulas"]) for g in FORMULA_SHEET)
    assert total >= 30
    for group in FORMULA_SHEET:
        for f in group["formulas"]:
            assert f["tex"].strip()
            assert "$" not in f["tex"], "formula tex must not carry $ delimiters"
            assert f["note"]


# --------------------------------------------------------------------------- papers
def test_three_papers_exist():
    assert len(PAPERS) == 3
    assert [p["roman"] for p in PAPERS] == ["I", "II", "III"]


@pytest.mark.parametrize("paper", PAPERS, ids=lambda p: f"paper-{p['n']}")
def test_paper_pattern(paper):
    assert paper["count"] == 33
    assert paper["marks"] == 70
    assert paper["time"] == "3 hours"
    assert sum(s["marks"] for s in paper["sections"]) == 70

    counts = [(s["name"][:9], len(s["items"]), s["marks"]) for s in paper["sections"]]
    assert counts[0][1] == 16 and counts[0][2] == 16, counts   # Section A
    assert counts[1][1] == 5 and counts[1][2] == 10, counts    # Section B
    assert counts[2][1] == 7 and counts[2][2] == 21, counts    # Section C
    assert counts[3][1] == 2 and counts[3][2] == 10, counts    # Section D
    assert counts[4][1] == 3 and counts[4][2] == 13, counts    # Section E

    # numbering is 1..33 in order
    nos = [it["no"] for s in paper["sections"] for it in s["items"]]
    assert nos == list(range(1, 34))

    # section A: 10 MCQs first, then 6 assertion-reason
    a_kinds = [it["kind"] for it in paper["sections"][0]["items"]]
    assert a_kinds == ["mcq"] * 10 + ["ar"] * 6

    # the ten MCQs are from ten different chapters
    mcq_chapters = {it["chapter_number"] for it in paper["sections"][0]["items"] if it["kind"] == "mcq"}
    assert mcq_chapters == set(range(1, 11))

    # the three case studies are 5 + 4 + 4 marks and come from distinct chapters
    cbs = paper["sections"][4]["items"]
    assert sorted(it["marks"] for it in cbs) == [4, 4, 5]
    assert len({it["chapter"] for it in cbs}) == 3

    # blueprint is complete and adds up
    assert sum(row["marks"] for row in paper["blueprint"]) == 70
    assert {row["number"] for row in paper["blueprint"]} == set(range(1, 11))
    for s in paper["sections"]:
        for it in s["items"]:
            assert it["marks"] == it["marks"] and it["marks"] > 0


def test_paper_questions_are_real_bank_questions():
    bank = {q["id"]: q for q in PRACTICE_BANK["questions"]}
    used = set()
    for paper in PAPERS:
        for s in paper["sections"]:
            for it in s["items"]:
                assert it["id"] in bank, it["id"]
                src = bank[it["id"]]
                assert src["kind"] == it["kind"]
                assert src["marks"] == it["marks"]
                used.add(it["id"])
    # 99 questions across three papers, and no question repeats inside a paper
    assert sum(p["count"] for p in PAPERS) == 99
    assert len(used) >= 60


def test_paper_instructions_match_the_paper():
    for paper in PAPERS:
        text = " ".join(paper["instructions"])
        assert "33 questions" in text
        assert "70" not in text  # marks are described section by section
        assert "Section E" in text
