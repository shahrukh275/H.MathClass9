# NCTB Class 9–10 Higher Mathematics — Bilingual PowerPoint Course

A complete, exam-oriented PowerPoint course for **NCTB Class 9–10 Higher Mathematics (উচ্চতর গণিত), 2026 edition**, delivered in two full editions — **বাংলা** and **English** — with interactive, line-by-line revealed solutions.

> Honest scope note: this repository contains the full bilingual slide system for all 15 chapters (incl. the mathematicians chapter) that are built and QA-verified. Two items are explicitly **not** finished and are labelled as pending everywhere: a *verified SSC board question bank* and *embedded figure diagrams*. See [Status](#status) below.

---

## What you get

- **15 chapters × 2 editions = 30 chapter decks**, plus a **Master Index** per edition.
- **1,022 slides** total; **260 hidden solution slides** that only appear when a solution button is clicked.
- **260 animation timelines** (`p:timing`) that reveal each solution step by step.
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
│   └── content/           # ch01.py … ch15.py (bilingual content)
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
python hm_run.py all     # builds all 30 chapter decks
python hm_index.py       # builds the 2 Master Index decks
python qa_validate.py    # structural QA
python qa_math.py        # math QA
python hm_docs.py        # regenerate progress + reports
```

Build a single chapter: `python hm_run.py 8`.

## QA snapshot (measured, not claimed)

- Structural QA: **32/32 decks valid**, all XML parts well-formed, all hyperlinks resolve, all decks 13.333″ × 7.5″.
- Math QA: **63/63 independent exact-arithmetic checks pass**.
- Rendering: decks exported through LibreOffice Impress; Bangla + inline math render correctly after splitting text into script-pure runs (Bengali vs Latin/math fonts).

## Status

| Area | State |
|---|---|
| All 15 chapters, Bangla + English | ✅ Complete |
| Hidden solution slides + line-by-line timing | ✅ Complete (260 each) |
| Navigation + language toggle | ✅ Complete |
| Formulas, examples, exercises, MCQ, CQ | ✅ Complete (curriculum-aligned, math-verified) |
| Verified SSC board question bank (2018–2025) | ⛔ Pending — not ingested; in-deck Qs are AI-authored practice, never labelled as board questions |
| Embedded figure diagrams (constructions/solids) | ⚠️ Partial — described in text; rendered images not yet embedded |

See `QUESTION_BANK_INDEX.md` and `SOURCE_REFERENCES.md` for the exact sourcing position, and `progress_tracker/master_progress.md` for the full tracker.

## Sources

- NCTB official textbook, 2026 edition (Bangla 342 pp., English 354 pp.). Both are scanned images without a text layer; chapter structure was confirmed from the rendered table of contents and content is authored to the NCTB syllabus. Details in `SOURCE_REFERENCES.md`.
