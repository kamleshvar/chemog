"""Build three full sample papers out of the chapter question banks.

Nothing here is written twice: every question in a paper is a question that
already lives in a chapter's practice bank, so the papers, the practice page and
the printed chapters can never drift apart. The builder only decides *which*
bank questions go into which paper and in what order.

Pattern (33 questions, 70 marks, 3 hours):
    Section A  16 x 1 = 16   ten MCQ (one per chapter) + six assertion-reason
    Section B   5 x 2 = 10   very short answer
    Section C   7 x 3 = 21   short answer
    Section D   2 x 5 = 10   long answer
    Section E   3 case-based = 13   (one 5-mark case + two 4-mark cases)
"""

from __future__ import annotations

import copy
import random

ROMAN = ["I", "II", "III"]
TITLES = ["The first full pass", "The second wind", "The final rehearsal"]
ACCENTS = ["#1f5fd0", "#c2255c", "#0b8f7a"]
TIME = "3 hours"

A_COUNT = 6      # assertion-reason questions in section A
B_COUNT = 5
C_COUNT = 7
D_COUNT = 2
E_COUNT = 3
E_MARKS = 13


def _bank(chapters: list[dict], kind: str) -> list[dict]:
    out: list[dict] = []
    for ch in chapters:
        out.extend(ch.get("bank", {}).get(kind, []))
    return out


def _deal(pool: list[dict], papers: int, per_paper: int, seed: int) -> list[list[dict]]:
    """Shuffle a pool deterministically and deal ``per_paper`` items to each paper."""
    items = copy.deepcopy(pool)
    random.Random(seed).shuffle(items)
    hands = [items[k * per_paper : (k + 1) * per_paper] for k in range(papers)]
    return hands


def _pick_mcqs(chapters: list[dict], papers: int = 3) -> list[list[dict]]:
    """One MCQ per chapter per paper, rotating through each chapter's five."""
    hands = [[] for _ in range(papers)]
    for i, ch in enumerate(chapters):
        mcqs = ch.get("bank", {}).get("mcq", [])
        if not mcqs:
            continue
        for k in range(papers):
            hands[k].append(copy.deepcopy(mcqs[(i + k) % len(mcqs)]))
    return hands


def _pick_ars(chapters: list[dict], papers: int = 3) -> list[list[dict]]:
    """Six assertion-reason questions per paper, interleaved so papers differ."""
    # Interleave by item index so the first round takes the first A-R question
    # of each chapter and the second round takes the second.
    ordered: list[dict] = []
    depth = max((len(ch.get("bank", {}).get("ar", [])) for ch in chapters), default=0)
    for j in range(depth):
        for ch in chapters:
            ars = ch.get("bank", {}).get("ar", [])
            if j < len(ars):
                ordered.append(copy.deepcopy(ars[j]))
    return [ordered[k * A_COUNT : (k + 1) * A_COUNT] for k in range(papers)]


def _pick_las(chapters: list[dict], papers: int = 3) -> list[list[dict]]:
    """Two long answers per paper, spread across different chapters."""
    n = len(chapters)
    hands: list[list[dict]] = [[] for _ in range(papers)]
    used: set[tuple[int, int]] = set()
    for k in range(papers):
        for t in range(D_COUNT):
            for step in range(n):
                ci = (k * D_COUNT + t * max(1, n // 2) + step) % n
                las = chapters[ci].get("bank", {}).get("la", [])
                if not las:
                    continue
                found = False
                for offset in range(len(las)):
                    li = (k + offset) % len(las)
                    if (ci, li) in used:
                        continue
                    used.add((ci, li))
                    hands[k].append(copy.deepcopy(las[li]))
                    found = True
                    break
                if found:
                    break
    return hands


def _pick_cbs(chapters: list[dict], papers: int = 3) -> list[list[dict]]:
    """Three case-based questions per paper whose parts add up to 13 marks."""
    n = len(chapters)
    candidates: list[tuple[int, dict]] = []
    for ch in chapters:
        for q in ch.get("bank", {}).get("cb", []):
            candidates.append((ch["number"], copy.deepcopy(q)))
    used_chapters: set[int] = set()
    hands: list[list[dict]] = []
    start = 0
    for k in range(papers):
        chosen: list[tuple[int, dict]] | None = None
        # Prefer chapters not yet used by an earlier paper.
        for prefer_fresh in (True, False):
            for s in range(len(candidates)):
                triple: list[tuple[int, dict]] = []
                seen: set[int] = set()
                for off in range(len(candidates)):
                    num, q = candidates[(s + off) % len(candidates)]
                    if num in seen:
                        continue
                    if prefer_fresh and num in used_chapters:
                        continue
                    seen.add(num)
                    triple.append((num, q))
                    if len(triple) == E_COUNT:
                        break
                if len(triple) == E_COUNT and sum(q["marks"] for _, q in triple) == E_MARKS:
                    chosen = triple
                    break
            if chosen:
                break
        if chosen is None:
            # Fallback for an incomplete book: take the first three distinct chapters.
            chosen = []
            seen = set()
            for num, q in candidates:
                if num in seen:
                    continue
                seen.add(num)
                chosen.append((num, q))
                if len(chosen) == E_COUNT:
                    break
        for num, _ in chosen:
            used_chapters.add(num)
        hands.append([q for _, q in chosen])
    return hands


def _section(name: str, instr: str, items: list[dict]) -> dict:
    return {
        "name": name,
        "instr": instr,
        "items": items,
        "marks": sum(it["marks"] for it in items),
    }


def _instructions(n_questions: int, total: int, sec_a: int, e_marks: int) -> list[str]:
    return [
        f"There are {n_questions} questions in all. All questions are compulsory.",
        "This question paper has five sections: Section A, Section B, Section C, Section D and Section E.",
        f"Section A contains {sec_a} questions of 1 mark each: {sec_a - A_COUNT} multiple-choice questions followed by {A_COUNT} assertion–reason questions.",
        f"Section B contains {B_COUNT} questions of 2 marks each; Section C contains {C_COUNT} questions of 3 marks each; Section D contains {D_COUNT} questions of 5 marks each.",
        f"Section E contains {E_COUNT} case-based questions carrying {e_marks} marks in all. Each case has sub-parts; attempt all of them.",
        "There is no overall choice. Internal choice has not been provided; write the most appropriate answer.",
        "Use of calculators is not allowed. Draw diagrams wherever necessary. Write balanced equations with states wherever they apply.",
    ]


def build_papers(chapters: list[dict]) -> list[dict]:
    """Return the three sample papers, or fewer if the banks are incomplete."""
    chapters = sorted(chapters, key=lambda c: c["number"])
    if not chapters:
        return []

    papers_n = len(ROMAN)
    a_hands = _pick_mcqs(chapters, papers_n)
    ar_hands = _pick_ars(chapters, papers_n)
    b_hands = _deal(_bank(chapters, "vsa"), papers_n, B_COUNT, seed=20261)
    c_hands = _deal(_bank(chapters, "sa"), papers_n, C_COUNT, seed=20262)
    d_hands = _pick_las(chapters, papers_n)
    e_hands = _pick_cbs(chapters, papers_n)

    papers: list[dict] = []
    for k in range(papers_n):
        sections: list[dict] = []
        number = 0

        def stamp(items: list[dict], mcq_first: bool = False) -> list[dict]:
            nonlocal number
            out = []
            if mcq_first:
                ordered = sorted(items, key=lambda q: (0 if q.get("kind") == "mcq" else 1, q.get("chapter_number", 0)))
            else:
                ordered = sorted(items, key=lambda q: q.get("chapter_number", 0))
            for it in ordered:
                number += 1
                q = dict(it)
                q["no"] = number
                out.append(q)
            return out

        sec_a_items = stamp(a_hands[k] + ar_hands[k], mcq_first=True)
        sec_b_items = stamp(b_hands[k])
        sec_c_items = stamp(c_hands[k])
        sec_d_items = stamp(d_hands[k])
        sec_e_items = stamp(e_hands[k])

        if sec_a_items:
            sections.append(
                _section(
                    "Section A · Multiple choice and assertion–reason",
                    f"Questions 1–{len(a_hands[k])} are multiple-choice questions with one correct option. "
                    f"Questions {len(a_hands[k]) + 1}–{len(sec_a_items)} are assertion–reason questions: "
                    "choose (a) if both A and R are true and R is the correct explanation of A; (b) if both are true "
                    "but R is not the correct explanation of A; (c) if A is true but R is false; (d) if A is false but R is true.",
                    sec_a_items,
                )
            )
        if sec_b_items:
            sections.append(_section("Section B · Very short answer", "Answer in one or two sentences or with a short calculation.", sec_b_items))
        if sec_c_items:
            sections.append(_section("Section C · Short answer", "Answer briefly with reasons, equations or calculations. Show the steps in numericals.", sec_c_items))
        if sec_d_items:
            sections.append(_section("Section D · Long answer", "Answer in about five points or with a complete derivation, equation or calculation.", sec_d_items))
        if sec_e_items:
            sections.append(_section("Section E · Case-based", "Read each passage carefully and answer all the sub-parts that follow.", sec_e_items))

        every = [it for s in sections for it in s["items"]]
        marks = sum(it["marks"] for it in every)

        # Blueprint: marks per chapter, in chapter order.
        by_ch: dict[int, dict] = {}
        for it in every:
            entry = by_ch.setdefault(
                it["chapter_number"],
                {"number": it["chapter_number"], "title": it.get("chapter_title", "Unknown"), "marks": 0, "accent": it.get("accent", "#1f5fd0")},
            )
            entry["marks"] += it["marks"]
        blueprint = [by_ch[n] for n in sorted(by_ch)]

        papers.append(
            {
                "n": k + 1,
                "roman": ROMAN[k],
                "title": TITLES[k],
                "accent": ACCENTS[k],
                "marks": marks,
                "time": TIME,
                "count": len(every),
                "instructions": _instructions(len(every), marks, len(sec_a_items), sum(x["marks"] for x in sec_e_items)),
                "blueprint": blueprint,
                "sections": sections,
            }
        )
    return papers
