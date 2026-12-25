# AGENTS.md — repository memory

## What this repo is
Bilingual (Bangla/English) PowerPoint course for NCTB Class 9–10 Higher Mathematics (2026). Content modules live in `python_scripts/content/chNN.py`; decks are generated, never hand-edited.

## Build
```bash
cd python_scripts
python hm_run.py all      # 30 chapter decks
python hm_index.py        # 2 master index decks
python qa_validate.py     # -> quality_assurance/structural_qa.json
python qa_math.py         # -> quality_assurance/math_qa.json
python qa_content.py      # -> quality_assurance/content_qa.json (provenance, duplicates, coverage)
# Udvash scans have no text layer: render pages and read them
python3 -c "import pymupdf; d=pymupdf.open('udvash.pdf'); d[47].get_pixmap(dpi=90).save('p48.png')"
python hm_figs.py         # renders diagrams -> ../diagrams (Pillow)
python hm_docs.py         # regenerates the *.md reports
python fetch_board.py     # re-scrapes the board bank -> verified_board_questions/raw.json
python hm_run.py 5        # single chapter
```

Order matters: `hm_figs.py` → `hm_run.py` → `hm_index.py` → the three QA scripts →
`hm_docs.py` (the docs read the QA JSON files and the built decks). `hm_docs.py` also writes `textbook_analysis/coverage_checklist.md` from measured deck contents.

## Critical conventions (learned the hard way)
- **Mixed-script text must be split into script-pure runs.** `Deck._add_runs` splits Bengali vs Latin/math and assigns the Bengali font to Bengali runs and Arial to Latin runs, setting `a:latin/a:ea/a:cs` in that schema order plus `lang`/`altLang`. Without this, inline math adjacent to Bengali is reordered/garbled in renderers.
- **Do not use decorative Unicode** in button labels (`▸ ‹ › ☰ ⌂` render as tofu in Noto Sans Bengali). Use ASCII arrows (`<`, `>`) and words.
- Coordinates passed to `Deck._button/_text` must be `Inches(...)` (EMU). Passing a raw float inch value (e.g. `1.55`) puts the shape at the top of the slide. This bit the master index once.
- Solution slides are hidden with `show="0"` on `p:sld`; they are reached only by hyperlink. `finalize()` computes prev/next across *visible* slides only, and gives hidden slides `prev = back`.
- `python-pptx` is used for structure; `hm_openxml.py` adds hyperlinks, hidden attribute and `p:timing` click sequences.

## Environment gotchas
- LibreOffice headless needs `LD_LIBRARY_PATH=/usr/lib/libreoffice/program` and a fresh `-env:UserInstallation=file:///tmp/lo_profile` to avoid stale/cached conversions. Kill lingering `soffice` with its PID first.
- **SymPy and matplotlib both segfault on import** in this container. Math QA is pure Python (`fractions`, `math`) and diagrams are drawn with Pillow (`hm_figs.py`). Do not reintroduce either library.
- Board MCQs live in `content/board.py` (Dhaka 2025) and `content/board_2025.py` (2025 papers of nine boards + four triangle-centre items); board CQs live in `content/board_cq.py`. All three are merged into chapters by `content/__init__.py`. Keep the source string and never add a board badge to an AI-authored question.
- Board CQs are stored per sub-question (`parts` + `part_solutions`); the build gives each part its own hidden, animated solution slide and button.
- Alternative methods live in `content/alt_methods.py` keyed by (chapter, kind, index); the conventional method must stay the default `std` solution. In-text কাজ / নিজে কর tasks live in `content/activities.py` and per-part board-CQ alternatives in `content/cq_part_alts.py` keyed by (chapter, cq index, part label).
- Every hidden solution slide gets an explicit Hide Solution button from `Deck.finalize`. `qa_validate.py` asserts it, plus shape bounds, hidden-slide reachability and a solution link on every question slide. Do not weaken those assertions to make a build pass.
- Concept, formula and callout slides reveal paragraph by paragraph via `animate_paragraph_sequence`; keep new slide types animated if they contain a line-by-line body.
- Noto Sans Bengali is installed via `fonts-beng`.

## Known gaps
- Chapter 6 (অসমতা) has no verified board CQ: the 2025 papers in `raw.json` contain none. Do not invent one.
- Board coverage is 2022, 2023 and 2025 papers (2024 is still unread even though `raw.json` holds 180 items for it), plus 19 Udvash bank MCQs from 2019-2025. 2015-2021 board papers are not in the repo yet.

## Non-negotiables
- Never claim a question is a verified SSC board question unless it was actually fetched and checked. Practice MCQs/CQs are AI-authored and must stay unbadged.
- When a published answer key disagrees with the mathematics, use the correct value and say so in the steps (two live examples: the Dhaka clock-angle item and the Cumilla infinite-series item).
- Keep `main` as the only branch (project requirement) and update the generated reports after any content change.
