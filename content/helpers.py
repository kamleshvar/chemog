"""Small rendering helpers shared by the Flask views and templates."""
from __future__ import annotations

import html
import re

from markupsafe import Markup

_MATH = re.compile(r"(?<!\\)\$(.+?)(?<!\\)\$", re.S)


def math_filter(text) -> Markup:
    """Wrap ``$...$`` snippets so the browser can typeset them with KaTeX.

    Content strings are trusted HTML authored inside ``content/``. Everything
    inside a pair of dollars is treated as TeX, escaped for the attribute and
    left as readable source text for no-JS / pre-hydration fallbacks.
    """
    if text is None:
        return Markup("")

    def repl(match: re.Match) -> str:
        tex = match.group(1).strip()
        attr = html.escape(tex, quote=True)
        return f'<span class="m" data-tex="{attr}">{html.escape(tex)}</span>'

    return Markup(_MATH.sub(repl, str(text)))


def tex_attr(tex: str) -> str:
    """Escape a TeX string for use inside a data attribute."""
    return html.escape(tex.strip(), quote=True)
