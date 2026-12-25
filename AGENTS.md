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
python hm_figs.py         # renders diagrams -> ../diagrams (Pillow)
python hm_docs.py         # regenerates the *.md reports
python hm_run.py 5        # single chapter
```

## Critical conventions (learned the hard way)
- **Mixed-script text must be split into script-pure runs.** `Deck._add_runs` splits Bengali vs Latin/math and assigns the Bengali font to Bengali runs and Arial to Latin runs, setting `a:latin/a:ea/a:cs` in that schema order plus `lang`/`altLang`. Without this, inline math adjacent to Bengali is reordered/garbled in renderers.
- **Do not use decorative Unicode** in button labels (`▸ ‹ › ☰ ⌂` render as tofu in Noto Sans Bengali). Use ASCII arrows (`<`, `>`) and words.
- Coordinates passed to `Deck._button/_text` must be `Inches(...)` (EMU). Passing a raw float inch value (e.g. `1.55`) puts the shape at the top of the slide. This bit the master index once.
- Solution slides are hidden with `show="0"` on `p:sld`; they are reached only by hyperlink. `finalize()` computes prev/next across *visible* slides only, and gives hidden slides `prev = back`.
- `python-pptx` is used for structure; `hm_openxml.py` adds hyperlinks, hidden attribute and `p:timing` click sequences.

## Environment gotchas
- LibreOffice headless needs `LD_LIBRARY_PATH=/usr/lib/libreoffice/program` and a fresh `-env:UserInstallation=file:///tmp/lo_profile` to avoid stale/cached conversions. Kill lingering `soffice` with its PID first.
- **SymPy and matplotlib both segfault on import** in this container. Math QA is pure Python (`fractions`, `math`) and diagrams are drawn with Pillow (`hm_figs.py`). Do not reintroduce either library.
- Board MCQs live in `content/board.py`, merged into chapters by `content/__init__.py`; keep the source string and never add a board badge to an AI-authored question.
- Noto Sans Bengali is installed via `fonts-beng`.

## Non-negotiables
- Never claim a question is a verified SSC board question unless it was actually fetched and checked. Current in-deck MCQs/CQs are AI-authored practice.
- Keep `main` as the only branch (project requirement) and update the generated reports after any content change.
