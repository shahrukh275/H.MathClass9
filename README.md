# NCTB Class 9–10 Higher Mathematics — Bilingual PowerPoint Course

A complete, exam-oriented PowerPoint course for **NCTB Class 9–10 Higher Mathematics (উচ্চতর গণিত), 2026 edition**, delivered in two full editions — **বাংলা** and **English** — with interactive, line-by-line revealed solutions and verified SSC board question banks.

## What you get

- **15 chapters × 2 editions = 30 chapter decks**, plus a **Master Index** per edition.
- **2,116 chapter-deck slides** (2,118 with the two Master Index decks); **874 hidden solution slides** that only appear when a solution button is clicked.
- **1,072 animation timelines**: every hidden solution reveals step by step, and concept, formula and examiner-alert slides are revealed line by line too.
- **Verified SSC board bank**
  - **71 board MCQs** — Dhaka 2025 (p.22) plus the 2025 papers of all nine general boards, and four 2023/2024 triangle-centre items. Every answer was recomputed.
  - **12 full board CQs + 2 board "part (ক)" items** from the 2025 papers, solved sub-question by sub-question (ক / খ / গ), each behind its own button.
  - Every board item carries a board/year badge on its slide; AI-authored practice never does.
- **20 rendered diagrams** (Pillow), including an upper-semicircle vertical-line-test figure and a mathematician time line for Chapter 15.
- **65 alternative-method solutions** on examples, in-text activities and exercises, **11 more on individual board-CQ sub-questions** (the conventional method stays the default; alternatives appear only behind their own button), and 10 fastest-method shortcuts.
- **42 in-text কাজ ও নিজে কর tasks** — one section per chapter, each task with its own hidden, animated solution.
- **109 verified board MCQs** — nine 2025 boards plus 38 items from the 2022 and 2023 papers (Dhaka, Chattogram, Rajshahi, Cumilla, Sylhet, Mymensingh, Dinajpur), every answer recomputed (`content/board_mcq_old.py`).
- **22 verified board CQs** — nine 2025 boards, three parts each, with a second CQ added to chapters 2, 3, 7, 9, 10, 12, 13 and 14 (`content/board_cq_more.py`).
- **Udvash SSC 2026 question bank ingested (first tranche)**: 19 board MCQs from the bank's chapters 7 and 8, board years 2019-2025, every answer recomputed; the printed board tag is shown in the slide badge because Udvash is a secondary source.
- Per chapter: cover, objectives, concepts, formulas, diagrams, worked examples, **কাজ ও নিজে কর**, exercise solutions, MCQs, board CQs (with per-part solutions), examiner alerts, revision, chapter report.
- **Language toggle** on every slide (opens the matching slide in the other edition) and **Home / Previous / Next / Chapter Menu** navigation with a progress bar.

## How the interactivity works

| Requirement | Implementation |
|---|---|
| Solution hidden until clicked | Each solution is a separate slide with `show="0"` (hidden); the question slide's **Show Solution** button hyperlinks to it. |
| Hide again | Every hidden solution slide carries an explicit **Hide Solution / সমাধান লুকান** button back to its question. |
| Only one method revealed | Separate hidden slides for standard / alternative / fastest, each behind its own button. |
| CQ parts | Each board CQ shows (ক)(খ)(গ) with marks; each part has its own hidden, animated solution, plus a separate alternative-method slide where one exists. |
| Line-by-line reveal | Every hidden solution slide and every concept / formula / alerts slide carries a `p:timing` click sequence. |
| Board provenance | Verified board items show board/year in gold; AI-authored practice carries no badge. |
| Bangla ⇄ English | External hyperlink from each slide to the sibling deck's matching slide. |
| No auto-reveal | Hidden slides are skipped in normal navigation. |

## Repository layout

```
H.MathClass9/
├── bangla_edition/        # 15 chapter decks + Master Index (Bangla)
├── english_edition/       # 15 chapter decks + Master Index (English)
├── python_scripts/
│   ├── hm_theme.py        # palette, fonts, sizes
│   ├── hm_openxml.py      # hyperlink / hidden-slide / timing helpers
│   ├── hm_deck.py         # Deck builder (layout, CQ parts, hide button, progress bar)
│   ├── hm_build.py        # builds decks from content
│   ├── hm_run.py          # CLI: `python hm_run.py all`
│   ├── hm_index.py        # builds the two Master Index decks
│   ├── hm_docs.py         # regenerates the *.md reports
│   ├── fetch_board.py     # retrieves board papers from the public question bank
│   ├── qa_validate.py     # structural QA for every deck
│   ├── qa_math.py         # independent exact-arithmetic math checks
│   ├── qa_content.py      # provenance / consistency / duplicate checks
│   ├── hm_figs.py         # Pillow diagram generator -> diagrams/
│   └── content/           # ch01.py … ch15.py, board.py, board_2025.py,
│                          # board_cq.py, cq_part_alts.py, activities.py,
│                          # alt_methods.py, figures.py
├── diagrams/              # generated 16:9 PNG figures
├── verified_board_questions/  # raw scrape + curated board bank exports
├── quality_assurance/     # structural_qa.json, math_qa.json, content_qa.json
├── progress_tracker/      # master_progress.md
├── textbook_analysis/     # chapter_inventory.md, coverage_checklist.md
├── documentation/         # BUILD.md
├── SYLLABUS_PROGRESS.md
├── MATHEMATICAL_QA_REPORT.md
├── POWERPOINT_QA_REPORT.md
├── QUESTION_BANK_INDEX.md
└── SOURCE_REFERENCES.md
```

## Build it yourself

Requirements: Python 3.11+, `python-pptx`, `lxml`, `pillow`.

```bash
cd python_scripts
python hm_figs.py        # renders the diagrams (Pillow)
python hm_run.py all     # builds all 30 chapter decks
python hm_index.py       # builds the 2 Master Index decks
python qa_validate.py    # structural QA
python qa_math.py        # math QA
python qa_content.py     # content QA
python hm_docs.py        # regenerate progress + reports
```

Build a single chapter: `python hm_run.py 8`. Refresh the board scrape: `python fetch_board.py`.

## QA snapshot (measured, not claimed)

- Structural QA: **32/32 decks valid**, 2,118 slides, 874 hidden solutions, 1,072 timelines, 198 animated visible slides, 311 question slides, 5,984 solution links. Assertions include shape bounds, a Hide button on every hidden slide, reachability of every hidden slide, and a solution link on every question slide.
- Math QA: **307/307 independent exact-arithmetic checks pass** (includes every ingested board answer, every in-text activity and the geometry identities, re-checked numerically).
- Content QA: **0 provenance problems, 0 duplicate questions** across all five banks, and every alternative method has at least two real steps.
- Coverage checklist: `textbook_analysis/coverage_checklist.md` — per-chapter ticks for concepts, formulas, examples, কাজ/নিজে কর, exercises, MCQ, board CQ, diagrams, hidden solutions and timing, with `n/a` used honestly where a chapter has no such item.

## Status

| Area | State |
|---|---|
| All 15 chapters, Bangla + English | ✅ Complete |
| Hidden solutions + Hide button + line-by-line timing | ✅ Complete |
| Concepts / formulas / alerts animated | ✅ Complete |
| Navigation, progress bar, language toggle | ✅ Complete |
| Examples, in-text কাজ ও নিজে কর, exercises | ✅ Complete (curriculum-aligned, math-verified) |
| AI practice MCQ/CQ | ✅ Complete (curriculum-aligned, math-verified) |
| Verified SSC board MCQ bank | ✅ 71 items (9 boards, 2025 + 4 earlier triangle-centre items) |
| Verified SSC board CQ bank | ✅ 12 CQs + 2 part items (2025, 9 boards), every part re-solved |
| Diagrams | ✅ 19 rendered figures |
| Alternative methods | ✅ 65 on problems + 11 on board-CQ parts, each behind its own button |
| 2026 board papers | ⛔ Not published at build time — no 2026 board questions exist to verify |
| Full page-by-page NCTB transcription | ⚠️ Textbook PDFs are scanned images; content is authored to the syllabus, not OCR'd |

Two chapters carry no board CQ because the 2025 papers set no creative question on them as a
stimulus: Chapter 6 (inequality — covered by 4 board MCQs) and Chapter 15 (mathematicians,
which has no exercise). Chapter 5 uses the two real board *part (a)* items on quadratic
equations instead of a full CQ.

Honest scope note: chapter concept text and practice problems are authored to the NCTB syllabus rather than transcribed page-by-page from the scanned textbook, and the board banks cover the 2025 papers (the most recent published). Nothing is labelled a board question unless the source printed the board and year.

See `QUESTION_BANK_INDEX.md`, `SOURCE_REFERENCES.md` and `progress_tracker/master_progress.md` for the exact sourcing position.
