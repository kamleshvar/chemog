# chemog

**Class XII chemistry, written to be read.** An ebook-style chemistry book built as a Flask application: ten chapters with original diagrams, worked examples, quick checks, a question bank, three sample papers with marking schemes, and a formula sheet. Every chapter and the full book can be downloaded as a PDF generated from the very same pages.

Adapted and reworked from the KVS Bengaluru Region Class XII Chemistry study material (2024–25). Content, diagrams, typography and code in this repository are original to chemog.

## Quick start

```bash
cd chemog
python -m venv .venv && source .venv/bin/activate    # optional
pip install -r requirements.txt
python app.py
```

Open <http://127.0.0.1:5000>. `PORT=5055 python app.py` changes the port. For development with auto-reload:

```bash
flask --app app run --debug
```

No database, no login, no build step. Reading progress, theme and font size are kept in the browser's `localStorage` only.

## Rebuilding the PDFs

The PDFs in `static/downloads/` are produced by a headless Chromium from the hidden `/print/...` routes, so they cannot drift from the website.

```bash
pip install playwright
playwright install chromium

flask --app app build-pdfs                 # all 10 chapters + the full book
flask --app app build-pdfs --only book     # just chemog-full-book.pdf
flask --app app build-pdfs --only kinetics # one chapter (slug or number)
```

The command prints each chapter (`/print/chapter/<slug>`) with A4 pages, background colours, a page footer and outlined bookmarks, and writes:

- `static/downloads/chemog-ch-01-solutions.pdf` … `chemog-ch-10-biomolecules.pdf`
- `static/downloads/chemog-full-book.pdf` (cover, contents, all chapters, formula sheet, three sample papers with marking schemes)

`build-pdfs` only needs Chromium; the normal website does not need Playwright at all.

## What is on the site

| Route | What it is |
| --- | --- |
| `/` | Landing page: what the book is, the ten chapters, practice links |
| `/chapters/<slug>` | The reader: hero, contents rail, sections, figures, worked examples, clickable checks, recap, chapter practice link |
| `/practice` | All 160 bank questions, filterable by chapter and type, searchable, answers hidden until revealed |
| `/papers` | Three 70-mark, 33-question sample papers with blueprint and toggleable marking scheme |
| `/formula-sheet` | Every formula card from all ten chapters, grouped by chapter |
| `/print/chapter/<slug>`, `/print/book` | Print views used to build the PDFs |
| `/downloads/<file>` | Serves the built PDFs from `static/downloads/` |
| `/healthz` | `{"status": "ok", "chapters": 10}` |

### Reader features

- **One source, two formats.** Website and PDF render from the same `content/` modules and share `static/css/chemog.css`.
- **Maths and chemistry.** TeX is written as `$...$` (or raw `tex` for formula cards) and typeset in the browser with vendored KaTeX + mhchem. If JavaScript is off, the raw TeX still shows and the checks fall back to static answers.
- **Quick checks.** Each chapter has interactive multiple-choice checks with a "why" explanation; the PDF prints the same checks with the answer underneath.
- **Practice filters.** Chapter, question type and free-text search filtering, "reveal all", and deep links such as `/practice?chapter=electrochemistry`.
- **Reader controls.** Paper / Sepia / Night themes and six text sizes, remembered between visits; reading progress per chapter; a "continue reading" style scroll bar and a TOC highlight. All stored locally.
- **Sample papers are assembled from the banks.** `content/papers.py` picks questions that already exist in the chapter banks, so nothing is duplicated and the practice page, papers, and PDFs always agree.

## Project layout

```
chemog/
├── app.py                      # Flask entry point, routes, `build-pdfs` CLI
├── content/
│   ├── __init__.py             # loads chapters, enriches blocks, builds bank/sheet/papers
│   ├── helpers.py              # `math` filter: $...$ → KaTeX-ready spans
│   ├── site.py                 # landing-page copy
│   ├── papers.py               # sample-paper builder (3 × 33 questions × 70 marks)
│   └── chapters/
│       ├── c01_solutions.py
│       ├── c02_electrochemistry.py
│       └── … c10_biomolecules.py
├── templates/                  # Jinja: site pages, macros, print views
├── static/
│   ├── css/chemog.css          # design system (canvas, sheets, figures, reader…)
│   ├── css/print.css           # A4 pages, book cover, paper layout
│   ├── js/chemog.js            # maths, checks, filters, themes, progress
│   ├── js/print.js             # print maths + readiness flag for the PDF builder
│   ├── fonts/                  # Fraunces, Newsreader, Instrument Sans (self-hosted)
│   ├── katex/                  # KaTeX + mhchem
│   ├── favicon.svg
│   └── downloads/              # generated PDFs
├── scripts/
│   ├── build_pdfs.py           # Playwright print pipeline
│   └── validate_chapters.py    # schema + content linter
├── tests/                      # pytest: content integrity + routes/print views
├── requirements.txt
└── README.md
```

## Content model

Each chapter is a plain Python dict in `content/chapters/cNN_*.py` under `CHAPTER`. There is no database; to change the book, edit the modules.

```python
CHAPTER = {
    "slug": "solutions", "number": 1, "unit_label": "Unit I", "title": "Solutions",
    "marks": 7, "minutes": 15, "accent": "#1f5fd0",
    "tagline": "...", "emblem": "<svg …>", "hook": ["…", "…"],
    "objectives": ["…"], "sections": [ … ], "recap": [{"term": "…", "text": "…"}],
    "bank": {"mcq": [...], "ar": [...], "vsa": [...], "sa": [...], "la": [...], "cb": [...]},
}
```

Sections hold blocks with a `t` discriminator:

| `t` | Fields | Renders as |
| --- | --- | --- |
| `p`, `lead` | `h` | paragraph (lead = larger intro paragraph) |
| `list` | `items` | bulleted list |
| `key` | `title`, `h` | accent "remember this" callout |
| `tip`, `warn` | `title`, `h` | highlighter tip / dashed warning |
| `formula` | `tex`, `note` | formula card (raw TeX, no `$`) — also collected into the formula sheet |
| `fig` | `svg`, `cap` | numbered figure in a frame |
| `table` | `head`, `rows`, `cap` | scrollable table |
| `ex` | `title`, `q`, `steps` (`[{h?, tex?}]`), `ans` | numbered worked example |
| `steps` | `items` (`[{h?, tex?}]`) | numbered mechanism / procedure |
| `check` | `q`, `opts` (4), `ans` (0–3), `why` | numbered interactive check (static in print) |
| `recall` | `q`, `a` | reveal-answer quick recall |

Strings are trusted HTML; inline maths is `$...$` (KaTeX, with `\ce{...}` via mhchem); a literal dollar is `\$`. Bank items:

- `mcq`: `{q, opts[4], ans, why}`
- `ar`: `{assertion, reason, ans, why}` — the four standard assertion–reason options are added automatically
- `vsa`, `sa`, `la`: `{q, a}` (2, 3 and 5 marks)
- `cb`: `{title, intro, parts: [{q, a, m}]}` — case-based, parts must total 4 or 5 marks

Derived data (`stats`, `formulas`, numbering, `id`s, `pdf` links) is attached by `content/__init__.py` and `app.py`, so authors only write content.

### Subject coverage

| # | Chapter | Marks | Typical paper weight |
| --- | --- | --- | --- |
| 1 | Solutions | 7 | Solid–liquid, Raoult, colligative properties, van't Hoff factor |
| 2 | Electrochemistry | 9 | Cells, Nernst, ΔG, conductance, batteries, corrosion |
| 3 | Chemical Kinetics | 8 | Rate laws, zero/first order, Arrhenius, catalysis |
| 4 | The d- and f-Block Elements | 8 | Transition trends, KMnO₄, K₂Cr₂O₇, lanthanoids, actinoids |
| 5 | Coordination Compounds | 7 | Werner, nomenclature, isomerism, VBT, CFT, applications |
| 6 | Haloalkanes and Haloarenes | 6 | SN1/SN2, Saytzeff, haloarene reactivity, polyhalogen compounds |
| 7 | Alcohols, Phenols and Ethers | 6 | Acidity, phenol reactions, Williamson ether, distinguishing tests |
| 8 | Aldehydes, Ketones and Carboxylic Acids | 8 | Nucleophilic addition, named reactions, acidity, HVZ |
| 9 | Amines | 6 | Basicity, Hinsberg/carbylamine, diazonium salts, azo coupling |
| 10 | Biomolecules | 5 | Carbohydrates, proteins, enzymes, vitamins, nucleic acids |

### Sample-paper pattern

Each paper is 3 hours, 33 questions, 70 marks, assembled from the banks:

| Section | Questions | Marks each | Total | Source |
| --- | --- | --- | --- | --- |
| A | 16 (10 MCQ + 6 assertion–reason) | 1 | 16 | MCQs: one per chapter, rotating; A–R: interleaved across chapters |
| B | 5 | 2 | 10 | `vsa` pool |
| C | 7 | 3 | 21 | `sa` pool |
| D | 2 | 5 | 10 | `la` pool, spread across chapters |
| E | 3 case-based | 5 + 4 + 4 | 13 | `cb` pool, distinct chapters |

Selection is deterministic (seeded) so rebuilds are stable, and the blueprint table on each paper is computed from the questions actually chosen.

## Adding or editing content

1. Edit the chapter module under `content/chapters/` (or add a new one and list it in `_CHAPTER_MODULES` in `content/__init__.py`).
2. Validate the schema and basic hygiene:

   ```bash
   python scripts/validate_chapters.py                         # all chapters
   python scripts/validate_chapters.py content/chapters/c02_electrochemistry.py
   ```

   The linter checks required keys, block field names, four options and in-range answers, case-based mark totals, 16-question bank counts, balanced `$` delimiters, well-formed SVG with a `viewBox` and `.fg` class, and that no forbidden site name leaks into the content.
3. Run the tests and look at the page.
4. Rebuild PDFs if you want the downloads refreshed: `flask --app app build-pdfs`.

## Tests

```bash
pip install pytest
pytest -q
```

- `tests/test_content.py` — chapter count and weightage (70 marks), schema lint per chapter, richness thresholds, bank sizes and marks, formula sheet coverage, and the full paper-assembly invariants (33 questions, 70 marks, section pattern 16/5/7/2/3, 10 + 6 section A, blueprint sums, every paper question traced back to a bank id).
- `tests/test_app.py` — every route and print view renders, practice page carries all 160 questions with hidden answers, papers page carries 99 questions and 99 marking-scheme blocks, custom 404s, static assets, no forbidden references in rendered pages or source files, and a download check for the built PDFs (skipped until `build-pdfs` has been run).

## Design notes

- **Fonts**: Fraunces (display), Newsreader (reading), Instrument Sans (interface) — self-hosted under `static/fonts/` (SIL Open Font License).
- **Palette**: a cool graph-paper canvas, white lab sheets, ink rules, and a fluorescent `--hi` yellow highlighter; each chapter sets its own `--accent` flame-test colour.
- **Themes**: Paper (default), Sepia, Night — all driven by CSS custom properties on `html[data-theme]`.
- **Diagrams**: every figure is hand-written inline SVG using a small shared class vocabulary (`.fg`, `.line`, `.acc`, `.paper`, `.hi`, …) so diagrams inherit theme colours and stay crisp in print.
- **Print**: `print.css` turns the same components into A4 pages; Chromium's `@page`/break rules handle pagination and the footer template prints "page X of Y".
- **No third-party trackers, no external requests**: fonts, KaTeX and scripts are all served locally.

## Credits & licence

Content reworked and re-illustrated from the KVS Bengaluru Region Class XII Chemistry study material (2024–25). Website design, diagrams, code and typography © chemog. Fonts are used under the SIL Open Font License; KaTeX and mhchem under their respective MIT licences (see `static/katex/`).
