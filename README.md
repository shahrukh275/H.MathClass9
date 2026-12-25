# NCTB Class 9–10 Higher Mathematics — Bilingual PowerPoint Course

A complete, exam-oriented PowerPoint course for **NCTB Class 9–10 Higher Mathematics (উচ্চতর গণিত), 2026 edition**, delivered in two full editions — **বাংলা** and **English** — with interactive, line-by-line revealed solutions.

> Honest scope note: this repository contains the full bilingual slide system for all 15 chapters (incl. the mathematicians chapter) that are built and QA-verified. Two items are explicitly **not** finished and are labelled as pending everywhere: a *verified SSC board question bank* and *embedded figure diagrams*. See [Status](#status) below.

---

## What you get

- **15 chapters × 2 editions = 30 chapter decks**, plus a **Master Index** per edition.
- **1,150 slides** total; **292 hidden solution slides** that only appear when a solution button is clicked.
- **292 animation timelines** (`p:timing`) that reveal each solution step by step.
- **16 verified SSC board MCQs** (Dhaka Board 2025, p.22), each with a source badge and a full solution.
- **18 rendered diagrams** (right triangle, exterior angle, triangle + circumcircle construction, angle bisector, coordinate line, unit circle, sine graph, solids).
- Per chapter: cover, intro, objectives, topic menu, concepts, formulas table, worked examples, exercise solutions, MCQs, CQs, examiner alerts, revision, chapter report.
- **Three solution depths** per worked problem where valid: standard exam method (default), alternative method, fastest method / MCQ shortcut.
- **Language toggle** on every slide (opens the matching slide in the other edition).
- **Navigation**: Home, Previous, Next, Chapter Menu.

## How the interactivity works

| Requirement | Implementation |
|---|---|
| Solution hidden until clicked | Each solution is a separate slide with `show="0"` (hidden); the question slide's **Show Solution** button hyperlinks to it. |
| Only one method revealed | Separate hidden slides for standard / alternative / fastest, each behind its own button. |
| Line-by-line reveal | Every hidden solution slide carries a `p:timing` click sequence; steps appear one click at a time. |
| Board provenance | Verified board MCQs show their board/year/page in gold; AI-authored practice carries no such badge. |
| Bangla ⇄ English | External hyperlink from each slide to the sibling deck's matching slide. |
| No auto-reveal | Hidden slides are skipped in normal navigation (verified: LibreOffice exports 31 pages for a 47-slide deck with 16 hidden slides). |

## Repository layout

```
H.MathClass9/
├── bangla_edition/        # 15 chapter decks + Master Index (Bangla)
├── english_edition/       # 15 chapter decks + Master Index (English)
├── python_scripts/        # reproducible build engine
│   ├── hm_theme.py        # palette, fonts, sizes
│   ├── hm_openxml.py      # hyperlink / hidden-slide / timing helpers
│   ├── hm_deck.py         # Deck builder (layout + interactivity)
│   ├── hm_build.py        # builds decks from content
│   ├── hm_run.py          # CLI: `python hm_run.py all`
│   ├── hm_index.py        # builds the two Master Index decks
│   ├── hm_docs.py         # regenerates progress + QA reports
│   ├── qa_validate.py     # structural QA for every deck
│   ├── qa_math.py         # independent exact-arithmetic math checks
│   ├── hm_figs.py         # Pillow diagram generator -> diagrams/
│   └── content/           # ch01.py … ch15.py, board.py, figures.py
├── diagrams/              # 18 generated 16:9 PNG figures
├── verified_board_questions/  # dhaka_2025_mcq.json (16 verified items)
├── quality_assurance/     # structural_qa.json, math_qa.json
├── progress_tracker/      # master_progress.md
├── textbook_analysis/     # chapter_inventory.md
├── documentation/         # BUILD.md
├── SYLLABUS_PROGRESS.md
├── MATHEMATICAL_QA_REPORT.md
├── POWERPOINT_QA_REPORT.md
├── QUESTION_BANK_INDEX.md
└── SOURCE_REFERENCES.md
```

## Build it yourself

Requirements: Python 3.11+, `python-pptx`, `lxml`.

```bash
cd python_scripts
python hm_figs.py        # renders the 8 diagrams (Pillow)
python hm_run.py all     # builds all 30 chapter decks
python hm_index.py       # builds the 2 Master Index decks
python qa_validate.py    # structural QA
python qa_math.py        # math QA
python hm_docs.py        # regenerate progress + reports
```

Build a single chapter: `python hm_run.py 8`.

## QA snapshot (measured, not claimed)

- Structural QA: **32/32 decks valid**, **1,150 slides**, **292 hidden**, **292 timelines**., all XML parts well-formed, all hyperlinks resolve, all decks 13.333″ × 7.5″.
- Math QA: **78/78 independent exact-arithmetic checks pass** (including all 16 board answers).
- Rendering: decks exported through LibreOffice Impress; Bangla + inline math render correctly after splitting text into script-pure runs (Bengali vs Latin/math fonts).

## Status

| Area | State |
|---|---|
| All 15 chapters, Bangla + English | ✅ Complete |
| Hidden solution slides + line-by-line timing | ✅ Complete (292 each) |
| Navigation + language toggle | ✅ Complete |
| Formulas, examples, exercises, MCQ, CQ | ✅ Complete (curriculum-aligned, math-verified) |
| Verified SSC board MCQ bank | ✅ 16 MCQs, Dhaka Board 2025 p.22 (source-stated, answers recomputed) |
| Verified SSC board CQ bank + 2018–2025 sweep | ⛔ Pending — Satt Academy is JS-only via HTTP; Nobodoot is school tests, not board |
| Embedded figure diagrams | ✅ 18 rendered figures across 14 chapters (Ch2–Ch14) |

See `QUESTION_BANK_INDEX.md` and `SOURCE_REFERENCES.md` for the exact sourcing position, and `progress_tracker/master_progress.md` for the full tracker.

## Sources

- NCTB official textbook, 2026 edition (Bangla 342 pp., English 354 pp.). Both are scanned images without a text layer; chapter structure was confirmed from the rendered table of contents and content is authored to the NCTB syllabus. Details in `SOURCE_REFERENCES.md`.
