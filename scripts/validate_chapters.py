"""Validate chapter modules before they are loaded by the site.

Usage:
    python scripts/validate_chapters.py                 # every chapter file
    python scripts/validate_chapters.py content/chapters/c02_electrochemistry.py

The validator execs each module in isolation (so one half-written chapter does
not hide errors in another) and checks the schema the templates rely on.
"""

from __future__ import annotations

import glob
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
CH_DIR = os.path.join(ROOT, "content", "chapters")

BLOCK_TYPES = {"p", "lead", "list", "key", "tip", "warn", "formula", "fig", "table", "ex", "steps", "check", "recall"}
BANK_COUNTS = {"mcq": 5, "ar": 2, "vsa": 3, "sa": 3, "la": 2, "cb": 1}

# Name of a reference site that must never appear in the book; spelled in two
# pieces so this linter itself does not trip the project's own grep test.
_FORBIDDEN = "as" + "tle"


def _strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _strings(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            yield from _strings(v)


def _check_dollars(s: str, where: str, errors: list[str]) -> None:
    # unescaped dollar signs must come in pairs; '$$' is not used by the filter
    count = len(re.findall(r"(?<!\\)\$", s))
    if count % 2:
        errors.append(f"{where}: odd number of unescaped '$' ({count}) — check inline math")
    if "$$" in s:
        errors.append(f"{where}: '$$' found — use single '$' for inline math and 'tex' for display")


def _check_svg(svg: str, where: str, errors: list[str]) -> None:
    if not isinstance(svg, str) or not svg.lstrip().startswith("<svg"):
        errors.append(f"{where}: svg must be a string starting with '<svg'")
        return
    if 'class="fg"' not in svg:
        errors.append(f"{where}: root <svg> needs class=\"fg\"")
    if "viewBox=" not in svg:
        errors.append(f"{where}: root <svg> needs a viewBox")
    try:
        root = ET.fromstring(svg)
    except ET.ParseError as exc:
        errors.append(f"{where}: SVG is not well-formed XML: {exc}")
        return
    ids = [el.attrib["id"] for el in root.iter() if "id" in el.attrib]
    if len(ids) != len(set(ids)):
        errors.append(f"{where}: duplicate ids inside SVG: {ids}")
    if _FORBIDDEN in svg.lower():
        errors.append(f"{where}: forbidden reference")


def validate_chapter(ch: dict, name: str) -> list[str]:
    errors: list[str] = []

    def err(msg: str) -> None:
        errors.append(f"{name}: {msg}")

    if not isinstance(ch, dict):
        return [f"{name}: CHAPTER is not a dict"]

    for key in ("slug", "number", "unit_label", "title", "marks", "minutes", "accent", "tagline", "emblem", "hook", "objectives", "sections", "recap", "bank"):
        if key not in ch:
            err(f"missing top-level key {key!r}")
    if errors:
        return errors

    if not isinstance(ch["number"], int) or not re.fullmatch(r"#[0-9a-fA-F]{6}", ch["accent"]):
        err("number must be int and accent must be a #rrggbb colour")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ch["slug"]):
        err("slug must be lowercase kebab-case")

    _check_dollars(ch["tagline"], "tagline", errors)
    try:
        ET.fromstring(ch["emblem"].strip())
    except ET.ParseError as exc:
        err(f"emblem is not well-formed SVG: {exc}")

    if not (1 <= len(ch["hook"]) <= 3):
        err("hook must contain 1–3 paragraphs")
    for i, h in enumerate(ch["hook"]):
        _check_dollars(h, f"hook[{i}]", errors)
    if not (3 <= len(ch["objectives"]) <= 6):
        err("objectives must contain 3–6 items")
    for i, o in enumerate(ch["objectives"]):
        _check_dollars(o, f"objectives[{i}]", errors)

    sec_ids: set[str] = set()
    n_fig = n_ex = n_check = n_formula = 0
    for si, sec in enumerate(ch["sections"]):
        where = f"sections[{si}]"
        for key in ("id", "kicker", "title", "blocks"):
            if key not in sec:
                err(f"{where}: missing {key!r}")
        if any(k not in sec for k in ("id", "kicker", "title", "blocks")):
            continue
        if sec["id"] in sec_ids:
            err(f"{where}: duplicate section id {sec['id']!r}")
        sec_ids.add(sec["id"])
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", sec["id"]):
            err(f"{where}: section id {sec['id']!r} must be kebab-case")
        _check_dollars(sec["title"], f"{where}.title", errors)
        for bi, b in enumerate(sec["blocks"]):
            bw = f"{where}.blocks[{bi}] ({b.get('t') if isinstance(b, dict) else type(b).__name__})"
            if not isinstance(b, dict) or b.get("t") not in BLOCK_TYPES:
                err(f"{bw}: unknown block type")
                continue
            t = b["t"]
            if t in ("p", "lead", "key", "tip", "warn"):
                if not b.get("h"):
                    err(f"{bw}: missing 'h'")
                for k in ("h", "title"):
                    if k in b:
                        _check_dollars(b[k], f"{bw}.{k}", errors)
            elif t == "list":
                if not b.get("items") or not all(isinstance(x, str) for x in b["items"]):
                    err(f"{bw}: 'items' must be a non-empty list of strings")
                for k in ("items",):
                    for j, x in enumerate(b.get(k, [])):
                        _check_dollars(x, f"{bw}.{k}[{j}]", errors)
            elif t == "formula":
                if not b.get("tex"):
                    err(f"{bw}: missing 'tex'")
                if not b.get("note"):
                    err(f"{bw}: missing 'note'")
                if b.get("note"):
                    _check_dollars(b["note"], f"{bw}.note", errors)
                n_formula += 1
            elif t == "fig":
                if not b.get("cap"):
                    err(f"{bw}: missing 'cap'")
                _check_dollars(b.get("cap", ""), f"{bw}.cap", errors)
                if b.get("svg") is not None:
                    _check_svg(b["svg"], bw, errors)
                n_fig += 1
            elif t == "table":
                head, rows = b.get("head"), b.get("rows")
                if not head or not rows:
                    err(f"{bw}: needs 'head' and 'rows'")
                else:
                    if len(head) > 6:
                        err(f"{bw}: keep tables to 6 columns or fewer (mobile + print)")
                    for ri, row in enumerate(rows):
                        if len(row) != len(head):
                            err(f"{bw}.rows[{ri}]: has {len(row)} cells, head has {len(head)}")
                        for ci, cell in enumerate(row):
                            _check_dollars(str(cell), f"{bw}.rows[{ri}][{ci}]", errors)
                    for ci, cell in enumerate(head):
                        _check_dollars(str(cell), f"{bw}.head[{ci}]", errors)
                if b.get("cap"):
                    _check_dollars(b["cap"], f"{bw}.cap", errors)
            elif t == "ex":
                for key in ("title", "q", "ans", "steps"):
                    if not b.get(key):
                        err(f"{bw}: missing {key!r}")
                steps = b.get("steps") or []
                if len(steps) < 2:
                    err(f"{bw}: needs at least 2 steps")
                for j, st in enumerate(steps):
                    if not isinstance(st, dict) or not (st.get("h") or st.get("tex")):
                        err(f"{bw}.steps[{j}]: needs 'h' or 'tex'")
                        continue
                    if st.get("h"):
                        _check_dollars(st["h"], f"{bw}.steps[{j}].h", errors)
                for key in ("title", "q", "ans"):
                    if b.get(key):
                        _check_dollars(b[key], f"{bw}.{key}", errors)
                n_ex += 1
            elif t == "steps":
                items = b.get("items") or []
                if not items:
                    err(f"{bw}: 'items' must be a non-empty list")
                for j, st in enumerate(items):
                    if not isinstance(st, dict) or not (st.get("h") or st.get("tex")):
                        err(f"{bw}.items[{j}]: needs 'h' or 'tex'")
                        continue
                    if st.get("h"):
                        _check_dollars(st["h"], f"{bw}.items[{j}].h", errors)
            elif t == "check":
                opts = b.get("opts") or []
                if len(opts) != 4:
                    err(f"{bw}: exactly 4 options required")
                if not isinstance(b.get("ans"), int) or not (0 <= b["ans"] < len(opts)):
                    err(f"{bw}: 'ans' must be an option index 0–3")
                if not b.get("why"):
                    err(f"{bw}: missing 'why'")
                for key in ("q", "why"):
                    if b.get(key):
                        _check_dollars(b[key], f"{bw}.{key}", errors)
                for j, o in enumerate(opts):
                    _check_dollars(str(o), f"{bw}.opts[{j}]", errors)
                n_check += 1
            elif t == "recall":
                if not b.get("q") or not b.get("a"):
                    err(f"{bw}: needs 'q' and 'a'")
                for key in ("q", "a"):
                    if b.get(key):
                        _check_dollars(b[key], f"{bw}.{key}", errors)

    if len(ch["sections"]) < 4:
        err("write at least 4 sections")
    if n_fig < 2:
        err(f"needs at least 2 'fig' blocks (found {n_fig})")
    if n_ex < 2:
        err(f"needs at least 2 'ex' blocks (found {n_ex})")
    if n_check < 2:
        err(f"needs at least 2 'check' blocks (found {n_check})")
    if n_formula < 2:
        err(f"needs at least 2 'formula' blocks (found {n_formula})")

    if not (4 <= len(ch["recap"]) <= 10):
        err("recap should have 4–10 entries")
    for i, r in enumerate(ch["recap"]):
        if not isinstance(r, dict) or not r.get("term") or not r.get("text"):
            err(f"recap[{i}]: needs 'term' and 'text'")
            continue
        for k in ("term", "text"):
            _check_dollars(r[k], f"recap[{i}].{k}", errors)

    bank = ch["bank"]
    if not isinstance(bank, dict):
        err("bank must be a dict")
        bank = {}
    for kind, expected in BANK_COUNTS.items():
        items = bank.get(kind, [])
        if not isinstance(items, list):
            err(f"bank.{kind} must be a list")
            continue
        lo, hi = expected, expected
        if not (lo <= len(items) <= hi):
            err(f"bank.{kind}: exactly {expected} questions required (found {len(items)})")
        for qi, q in enumerate(items):
            qw = f"bank.{kind}[{qi}]"
            if not isinstance(q, dict):
                err(f"{qw}: must be a dict")
                continue
            if kind == "mcq":
                if not q.get("q") or not q.get("why"):
                    err(f"{qw}: needs 'q' and 'why'")
                opts = q.get("opts") or []
                if len(opts) != 4:
                    err(f"{qw}: exactly 4 options required")
                if not isinstance(q.get("ans"), int) or not (0 <= q["ans"] < len(opts)):
                    err(f"{qw}: 'ans' must be an option index 0–3")
                for key in ("q", "why"):
                    _check_dollars(str(q.get(key, "")), f"{qw}.{key}", errors)
                for j, o in enumerate(opts):
                    _check_dollars(str(o), f"{qw}.opts[{j}]", errors)
            elif kind == "ar":
                for key in ("assertion", "reason", "why"):
                    if not q.get(key):
                        err(f"{qw}: missing {key!r}")
                    else:
                        _check_dollars(q[key], f"{qw}.{key}", errors)
                if not isinstance(q.get("ans"), int) or not (0 <= q["ans"] <= 3):
                    err(f"{qw}: 'ans' must be 0–3 (0 = A true, R explains A; 1 = both true, R does not explain; 2 = A true, R false; 3 = A false, R true)")
            elif kind == "cb":
                if not q.get("title") or not q.get("intro"):
                    err(f"{qw}: needs 'title' and 'intro'")
                parts = q.get("parts") or []
                if len(parts) < 2:
                    err(f"{qw}: needs at least 2 parts")
                total = 0
                for pi, p in enumerate(parts):
                    if not p.get("q") or not p.get("a") or not isinstance(p.get("m"), int) or p["m"] < 1:
                        err(f"{qw}.parts[{pi}]: needs 'q', 'a' and integer 'm' >= 1")
                        continue
                    total += p["m"]
                    for key in ("q", "a"):
                        _check_dollars(p[key], f"{qw}.parts[{pi}].{key}", errors)
                if total not in (4, 5):
                    err(f"{qw}: parts must add up to 4 or 5 marks (found {total})")
                for key in ("title", "intro"):
                    _check_dollars(str(q.get(key, "")), f"{qw}.{key}", errors)
            else:
                if not q.get("q") or not q.get("a"):
                    err(f"{qw}: needs 'q' and 'a'")
                else:
                    for key in ("q", "a"):
                        _check_dollars(q[key], f"{qw}.{key}", errors)

    # Anything at all mentioning the site we must not reference is an error.
    for s in _strings(ch):
        if _FORBIDDEN in s.lower():
            err("forbidden reference to another site found in content")
            break
    return errors


def load_module(path: str) -> dict:
    ns: dict = {}
    with open(path, encoding="utf-8") as fh:
        code = compile(fh.read(), path, "exec")
    exec(code, ns)
    return ns


def main(argv: list[str]) -> int:
    paths = argv[1:] or sorted(glob.glob(os.path.join(CH_DIR, "c[0-9][0-9]_*.py")))
    failed = 0
    for path in paths:
        name = os.path.basename(path)
        try:
            ns = load_module(path)
        except Exception as exc:  # noqa: BLE001
            print(f"{name}: FAILED TO LOAD — {type(exc).__name__}: {exc}")
            failed += 1
            continue
        ch = ns.get("CHAPTER")
        errors = validate_chapter(ch, name)
        if errors:
            failed += 1
            print(f"\n{name}: {len(errors)} problem(s)")
            for e in errors:
                print("  -", e)
        else:
            print(
                f"{name}: OK — ch.{ch['number']} {ch['title']} · "
                f"{len(ch['sections'])} sections · {sum(len(s['blocks']) for s in ch['sections'])} blocks · "
                f"{sum(len(v) for v in ch['bank'].values())} bank questions"
            )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
