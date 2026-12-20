"""Compact constructors for chapter content blocks.

The chapter files and their ``deep`` companions are large, so blocks are written
with these short helpers and stored as plain dicts at import time.  The templates
and the validator only ever see the resulting dicts.
"""

from __future__ import annotations


def P(h):  # noqa: N802
    return {"t": "p", "h": h}


def LEAD(h):  # noqa: N802
    return {"t": "lead", "h": h}


def L(items):  # noqa: N802
    return {"t": "list", "items": list(items)}


def K(h, title=None):  # noqa: N802
    b = {"t": "key", "h": h}
    if title:
        b["title"] = title
    return b


def TIP(h, title=None):  # noqa: N802
    b = {"t": "tip", "h": h}
    if title:
        b["title"] = title
    return b


def WARN(h, title=None):  # noqa: N802
    b = {"t": "warn", "h": h}
    if title:
        b["title"] = title
    return b


def F(tex, note):  # noqa: N802
    return {"t": "formula", "tex": tex, "note": note}


def FIG(svg, cap):  # noqa: N802
    return {"t": "fig", "svg": svg, "cap": cap}


def TB(head, rows, cap=""):  # noqa: N802
    b = {"t": "table", "head": list(head), "rows": [list(r) for r in rows]}
    if cap:
        b["cap"] = cap
    return b


def ST(items):  # noqa: N802
    out = []
    for it in items:
        if isinstance(it, str):
            out.append({"h": it})
        else:
            h, tex = (list(it) + [None])[:2]
            d = {"h": h or ""}
            if tex:
                d["tex"] = tex
            out.append(d)
    return {"t": "steps", "items": out}


def EX(title, q, steps, ans):  # noqa: N802
    return {"t": "ex", "title": title, "q": q, "steps": ST(steps)["items"], "ans": ans}


def CK(q, opts, ans, why):  # noqa: N802
    return {"t": "check", "q": q, "opts": list(opts), "ans": ans, "why": why}


def RC(q, a):  # noqa: N802
    return {"t": "recall", "q": q, "a": a}
