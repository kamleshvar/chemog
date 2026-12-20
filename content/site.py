"""Site-wide copy and landing page content for chemog."""

SITE = {
    "name": "chemog",
    "title": "chemog — Class XII chemistry, written to be read",
    "description": (
        "An ebook-style Class XII chemistry book: ten chapters with original diagrams, "
        "worked examples, quick checks, practice banks and sample papers. Read online "
        "or download each chapter or the full book as a PDF."
    ),
    "year": "2026",
    "ticker": [
        "ten chapters",
        "diagrams that explain",
        "worked examples",
        "quick checks",
        "practice + sample papers",
        "read online or as PDF",
    ],
    "nav": [
        {"label": "The book", "href": "/#book"},
        {"label": "Practice", "href": "/practice"},
        {"label": "Sample papers", "href": "/papers"},
        {"label": "Formula sheet", "href": "/formula-sheet"},
    ],
    "hero": {
        "kicker": "Class XII chemistry · built on the KVS Bengaluru study material",
        "title_1": "A chemistry book",
        "title_2": "you’ll actually finish.",
        "lede": (
            "Ten chapters of Class XII chemistry rebuilt as a proper ebook — clear "
            "explanations, original diagrams, worked examples you can follow, and "
            "small checks that keep you honest. Read it here, or take the exact "
            "same pages as a PDF."
        ),
        "primary": {"label": "Start reading", "href": "/chapters/solutions"},
        "secondary": {"label": "Download the full book", "href": "/downloads/chemog-full-book.pdf"},
        "note": "free to read · no account · progress stays on your device",
        "cover": {
            "kicker": "Class XII · chemistry",
            "title": "chemog",
            "sub": "Ten chapters, read properly.",
            "foot": "KVS Bengaluru material · reworked 2026",
            "chips": ["Solutions", "Electrochemistry", "Kinetics", "…"],
        },
        "float_card": {
            "kicker": "Chapter 01",
            "title": "Solutions",
            "meta": "7 marks · 10 sections",
            "note": "Why salt disappears — and why a diver’s blood doesn’t boil.",
        },
        "float_tag": "read · try · check",
    },
    "features": [
        {
            "icon": "flask",
            "title": "Diagrams that carry the idea",
            "text": "Cells, graphs, splitting diagrams and mechanisms are drawn from scratch for each idea — not dropped in as blurry scans.",
            "kicker": "original figures",
        },
        {
            "icon": "steps",
            "title": "Worked examples, step by step",
            "text": "Every calculation is laid out the way you would write it in an answer sheet: what is given, the relation, the numbers, the unit.",
            "kicker": "show your working",
        },
        {
            "icon": "check",
            "title": "Quick checks with instant feedback",
            "text": "Two or three questions inside each chapter. Pick an answer, see why it is right — or what you missed.",
            "kicker": "active recall",
        },
        {
            "icon": "file",
            "title": "The PDF matches this page",
            "text": "Chapter PDFs and the full book are generated from the same content and the same styles you are reading right now.",
            "kicker": "one source, two formats",
        },
    ],
    "practice": {
        "title": "Then go and practise.",
        "lede": (
            "Reading gets the idea in. Questions get it out. Every chapter’s question "
            "bank, three full sample papers and a one-page formula sheet live here too."
        ),
        "items": [
            {"label": "Practice bank", "href": "/practice", "unit": "questions",
             "key": "practice_count", "note": "MCQ, assertion–reason, case-based and written answers — filtered by chapter and type."},
            {"label": "Sample papers", "href": "/papers", "unit": "papers",
             "key": "paper_count", "note": "Three 70-mark papers with their marking schemes, built from the same bank."},
            {"label": "Formula sheet", "href": "/formula-sheet", "unit": "formulas",
             "key": "formula_count", "note": "Every formula from the book on one page, grouped by chapter."},
        ],
    },
    "band": ["read a page", "study the figure", "try the example", "answer the check", "practise the paper", "take the PDF"],
    "closing": {
        "title": "Open a chapter. Finish one tonight.",
        "lede": "No sign-up, no app to install. If you can open a browser you are already in.",
        "cta": {"label": "Start with Chapter 01", "href": "/chapters/solutions"},
    },
    "footer": {
        "line": "Class XII chemistry, written to be read.",
        "credit": "Adapted from the KVS Bengaluru Region Class XII Chemistry study material (2024–25). Reworked, re-illustrated and typeset for chemog.",
        "note": "Reads best with JavaScript on: formulas, quick checks and progress need it. PDFs work without it.",
    },
}
