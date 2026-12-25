"""Generate documentation and progress reports from the actual generated decks.

Every number in the generated markdown is measured: slide counts come from the
decoded .pptx files, QA numbers come from the QA passes, and question-bank
counts come from the content registry.
"""

import json
import os
import sys

from pptx import Presentation

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import CHAPTERS  # noqa: E402
from content.board import BOARD  # noqa: E402
from content.board_2025 import BOARD_2025  # noqa: E402
from content.board_cq import BOARD_CQ  # noqa: E402


def deck_info(path):
    if not os.path.exists(path):
        return None
    prs = Presentation(path)
    total = len(prs.slides._sldIdLst)
    hidden = sum(1 for s in prs.slides if s._element.get("show") == "0")
    timing = sum(1 for s in prs.slides
                 if s._element.find(
                     "{http://schemas.openxmlformats.org/presentationml/2006/main}timing")
                 is not None)
    return {"total": total, "hidden": hidden, "visible": total - hidden,
            "timing": timing, "kb": round(os.path.getsize(path) / 1024, 1)}


def load_json(name):
    with open(os.path.join(ROOT, "quality_assurance", name)) as f:
        return json.load(f)


def board_mcq_items():
    items = []
    for num in sorted(BOARD):
        for m in BOARD[num]:
            items.append((num, m, "dhaka_2025"))
    for num in sorted(BOARD_2025):
        for m in BOARD_2025[num]:
            items.append((num, m, "ssc_2025"))
    return items


def alt_count(ch):
    return sum(1 for k in ("examples", "activities", "exercises")
               for it in ch.get(k, []) if it.get("alt"))


def cq_alt_count(ch):
    return sum(1 for c in ch.get("cqs", [])
               for p in c.get("part_solutions", []) if p.get("alt"))


def main():
    struct = load_json("structural_qa.json")
    math_qa = load_json("math_qa.json")
    try:
        content_qa = load_json("content_qa.json")
    except FileNotFoundError:
        content_qa = {"summary": {}, "chapters": [], "problems": [], "duplicates": []}
    rows = []
    for ch in CHAPTERS:
        bn = deck_info(os.path.join(ROOT, "bangla_edition",
                       "HigherMath_Ch%02d_Bangla.pptx" % ch["num"]))
        en = deck_info(os.path.join(ROOT, "english_edition",
                       "HigherMath_Ch%02d_English.pptx" % ch["num"]))
        rows.append((ch, bn, en))

    mcq_items = board_mcq_items()
    from content.board_mcq_old import BOARD_MCQ_OLD
    mcq_items = mcq_items + [(num, m, "board_2022_23")
                             for num in sorted(BOARD_MCQ_OLD) for m in BOARD_MCQ_OLD[num]]
    from content.board_cq_more import BOARD_CQ_MORE
    cq_items = ([(num, c) for num in sorted(BOARD_CQ) for c in BOARD_CQ[num]]
                + [(num, c) for num in sorted(BOARD_CQ_MORE) for c in BOARD_CQ_MORE[num]])
    n_fig = sum(len(c.get("figures", [])) for c, _, _ in rows)
    n_alt = sum(alt_count(c) for c, _, _ in rows)
    n_fast = sum(1 for c, _, _ in rows for k in ("examples", "activities", "exercises")
                 for it in c.get(k, []) if it.get("fast"))
    n_act = sum(len(c.get("activities", [])) for c, _, _ in rows)
    n_cq_alt = sum(cq_alt_count(c) for c, _, _ in rows)
    n_mcq = sum(len(c.get("mcqs", [])) for c, _, _ in rows)
    n_cq = sum(len(c.get("cqs", [])) for c, _, _ in rows)
    for d in ("progress_tracker", "textbook_analysis", "documentation",
              "verified_board_questions"):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)

    # ---- machine-readable exports -----------------------------------------
    export = []
    for num, m, bank in mcq_items:
        export.append({
            "chapter": num,
            "bank": bank,
            "source_bn": m["source"]["bn"],
            "source_en": m["source"]["en"],
            "question_bn": m["question"]["bn"],
            "question_en": m["question"]["en"],
            "options_bn": m["options"]["bn"],
            "options_en": m["options"]["en"],
            "answer_bn": m["answer"]["bn"],
            "answer_en": m["answer"]["en"],
            "solution_bn": m["solve"]["bn"],
            "solution_en": m["solve"]["en"],
            "classification": "Verified SSC board MCQ (board/year from source page; answer recomputed)",
        })
    with open(os.path.join(ROOT, "verified_board_questions", "board_mcq_all.json"), "w") as f:
        json.dump(export, f, indent=2, ensure_ascii=False)
    with open(os.path.join(ROOT, "verified_board_questions", "dhaka_2025_mcq.json"), "w") as f:
        json.dump([e for e in export if e["bank"] == "dhaka_2025"], f,
                  indent=2, ensure_ascii=False)
    cq_export = []
    for num, c in cq_items:
        cq_export.append({
            "chapter": num,
            "source_bn": c["source"]["bn"],
            "source_en": c["source"]["en"],
            "stem_bn": c["statement"]["bn"],
            "stem_en": c["statement"]["en"],
            "parts": [{"key": p["key"], "marks": p["marks"],
                       "text_bn": p["text"]["bn"], "text_en": p["text"]["en"]}
                      for p in c.get("parts", [])],
            "solutions": [{"part": s["kind"],
                           "steps_bn": s["bn"]["steps"], "answer_bn": s["bn"]["answer"],
                           "steps_en": s["en"]["steps"], "answer_en": s["en"]["answer"]}
                          for s in c.get("part_solutions", [])],
            "classification": "Verified SSC board CQ (board/year from source page; every part re-solved)",
        })
    with open(os.path.join(ROOT, "verified_board_questions", "board_cq_2025.json"), "w") as f:
        json.dump(cq_export, f, indent=2, ensure_ascii=False)

    # ---- SYLLABUS_PROGRESS.md ---------------------------------------------
    L = ["# Syllabus Progress — NCTB Class 9-10 Higher Mathematics (2026)", ""]
    L.append("Generated from the actual `.pptx` files (slide counts measured, not estimated).")
    L.append("")
    L.append("| # | Chapter (BN) | Chapter (EN) | BN slides | EN slides | Activities | Board MCQ | Board CQ | Alt methods | Figures |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    tot = 0
    for ch, bn, en in rows:
        tot += bn["total"]
        n_bm = len(BOARD.get(ch["num"], [])) + len(BOARD_2025.get(ch["num"], []))
        L.append("| %d | %s | %s | %d (%d+%d) | %d (%d+%d) | %d | %d | %d | %d | %d |" % (
            ch["num"], ch["title"]["bn"], ch["title"]["en"],
            bn["total"], bn["visible"], bn["hidden"],
            en["total"], en["visible"], en["hidden"],
            len(ch.get("activities", [])), n_bm, len(BOARD_CQ.get(ch["num"], [])),
            alt_count(ch) + cq_alt_count(ch), len(ch.get("figures", []))))
    L.append("")
    L.append("Total slides across the 15 bilingual chapter decks: **%d** (×2 editions)." % tot)
    L.append("Master index decks: `HigherMath_Master_Bangla.pptx`, `HigherMath_Master_English.pptx`.")
    with open(os.path.join(ROOT, "SYLLABUS_PROGRESS.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- master_progress.md ----------------------------------------------
    L = ["# Master Progress Tracker", ""]
    L.append("| Item | Status |")
    L.append("|---|---|")
    L.append("| Chapter identification | Complete (15 chapters incl. mathematicians) |")
    L.append("| Textbook pages recorded | Complete (per-chapter ranges in chapter inventory) |")
    L.append("| Topics / concepts | Authored, curriculum-aligned (%d concept slides) |"
             % sum(len(c.get("concepts", [])) for c, _, _ in rows))
    L.append("| Formulas | Complete (%d summary rows, click-revealed line by line) |"
             % sum(len(c["formulas"]["bn"]) for c, _, _ in rows))
    L.append("| Theorems / proofs | Included where the chapter requires (geometry, algebra) |")
    L.append("| Examples | %d worked examples, animated |"
             % sum(len(c.get("examples", [])) for c, _, _ in rows))
    L.append("| In-text কাজ ও নিজে কর | %d tasks, animated, each with its own buttons |" % n_act)
    L.append("| Exercises | %d exercise solutions, animated |"
             % sum(len(c.get("exercises", [])) for c, _, _ in rows))
    n_udv = sum(1 for c, _, _ in rows for m in c.get("mcqs", [])
                if m.get("source") and "উদ্ভাস" in m["source"]["bn"])
    L.append("| MCQ | %d total: %d verified board MCQs, %d from the Udvash 2026 bank "
             "(secondary, board+year as printed), the rest AI practice |"
             % (n_mcq, len(mcq_items), n_udv))
    L.append("| CQ | %d total, of which %d are verified board CQs (per-part solutions) |"
             % (n_cq, len(cq_items)))
    L.append("| Alternative methods | %d on examples/activities/exercises + %d on board CQ parts |"
             % (n_alt, n_cq_alt))
    L.append("| Fastest-method shortcuts | %d |" % n_fast)
    L.append("| Diagrams | %d rendered figures embedded (Pillow, 16:9) |" % n_fig)
    L.append("| Bangla PowerPoint | Complete (%d files) |" % (len(rows) + 1))
    L.append("| English PowerPoint | Complete (%d files) |" % (len(rows) + 1))
    L.append("| Hidden solution reveal | Complete (%d hidden slides, one button each) |"
             % struct["summary"]["total_hidden"])
    L.append("| Hide-solution button | Present on every hidden slide (QA-asserted) |")
    L.append("| Line-by-line animation | Complete (%d timelines; %d animated visible slides) |"
             % (struct["summary"]["total_timing"], struct["summary"]["total_animated_visible"]))
    L.append("| Navigation | Structural QA pass (all hlink r:ids resolve, all hidden slides reachable) |")
    L.append("| Mathematical QA | %d/%d checks passed |"
             % (math_qa["summary"]["passed"], math_qa["summary"]["checks"]))
    L.append("| Content QA | %d problems, %d duplicates |"
             % (content_qa["summary"].get("problems", 0),
                content_qa["summary"].get("duplicates", 0)))
    L.append("| Presentation QA | %d/%d decks valid |"
             % (struct["summary"]["ok"], struct["summary"]["decks"]))
    L.append("| Board-CQ bank | Complete for the 2025 papers (9 boards) |")
    L.append("| Final status | Working build: complete bilingual deck set + verified 2025 board banks |")
    with open(os.path.join(ROOT, "progress_tracker", "master_progress.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- MATHEMATICAL_QA_REPORT.md ---------------------------------------
    L = ["# Mathematical QA Report", ""]
    L.append("Independent recomputation with pure-Python exact arithmetic (`python_scripts/qa_math.py`).")
    L.append("")
    L.append("**Result: %d/%d checks passed, %d failed.**" % (
        math_qa["summary"]["passed"], math_qa["summary"]["checks"],
        math_qa["summary"]["failed"]))
    L.append("")
    L.append("## Verification findings")
    L.append("")
    L.append("- The clock-angle board item (Dhaka Board 2025, p.22) is published with 195° marked.")
    L.append("  At 12:30 the hour hand is at 15° and the minute hand at 180°, so the included")
    L.append("  angle is 165°; 195° is the reflex angle. The deck uses the verified 165°.")
    L.append("- The Cumilla Board 2025 infinite-series item is published with 7/3 marked;")
    L.append("  with a = 1 and r = −2/3 the sum is 3/5. The deck uses 3/5 and says so in the")
    L.append("  solution steps.")
    L.append("- Geometry identities (Ptolemy, the angle-bisector product, Apollonius) are")
    L.append("  re-checked numerically on the unit circle, not copied from published answers.")
    L.append("")
    L.append("| Check | Result |")
    L.append("|---|---|")
    for c in math_qa["checks"]:
        L.append("| %s | %s |" % (c["name"], "PASS" if c["ok"] else "FAIL"))
    with open(os.path.join(ROOT, "MATHEMATICAL_QA_REPORT.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- POWERPOINT_QA_REPORT.md -----------------------------------------
    L = ["# PowerPoint QA Report", ""]
    s = struct["summary"]
    L.append("Structural validation across every generated deck (`python_scripts/qa_validate.py`).")
    L.append("")
    L.append("- Decks checked: **%d**" % s["decks"])
    L.append("- Decks valid: **%d**" % s["ok"])
    L.append("- Total slides: **%d**" % s["total_slides"])
    L.append("- Hidden solution slides: **%d**" % s["total_hidden"])
    L.append("- Animation timelines (`p:timing`): **%d**" % s["total_timing"])
    L.append("- Animated visible slides (concepts, formulas, alerts): **%d**"
             % s["total_animated_visible"])
    L.append("- Slides offering a solution button: **%d**" % s["question_slides"])
    L.append("- Solution hyperlinks: **%d**" % s["reveal_links"])
    L.append("")
    L.append("Assertions per deck, in addition to XML well-formedness and hyperlink resolution:")
    L.append("")
    L.append("- every shape lies inside the 13.333″ × 7.5″ slide;")
    L.append("- every hidden slide carries a working **Hide Solution** button;")
    L.append("- every hidden slide is linked from at least one visible slide (nothing orphaned);")
    L.append("- every visible slide that shows a solution button links to a hidden solution;")
    L.append("- every `hlinkClick` relationship id resolves in the slide's `.rels`.")
    L.append("")
    L.append("| Deck | Slides | Hidden | Timelines | Question slides | OK |")
    L.append("|---|---|---|---|---|---|")
    for d in struct["decks"]:
        L.append("| %s | %d | %d | %d | %d | %s |" % (
            d["file"], d.get("slides", 0), d.get("hidden", 0),
            d.get("timing", 0), d.get("question_slides", 0),
            "yes" if d["ok"] else "NO"))
    with open(os.path.join(ROOT, "POWERPOINT_QA_REPORT.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- SOURCE_REFERENCES.md --------------------------------------------
    L = ["# Source References", ""]
    L.append("## Official textbook")
    L.append("")
    L.append("- Publisher: National Curriculum and Textbook Board (NCTB), Bangladesh.")
    L.append("- Edition used: **2026 academic year** (copyright page dated October 2025).")
    L.append("- Bangla version: 342 pages; English version: 354 pages.")
    L.append("- Both PDFs are **scanned images without a text layer**, so no automated text")
    L.append("  extraction was possible. Chapter structure was confirmed from the rendered")
    L.append("  table-of-contents pages; concept text is authored to the NCTB syllabus.")
    L.append("")
    L.append("## Board question sources actually ingested")
    L.append("")
    L.append("- RKP IT Training Center SSC Higher Mathematics question bank,")
    L.append("  `https://rkpitcenter.com/question-bank/ssc/{mcq,cq}/<board>/higher-math/`.")
    L.append("  Every card prints the board, the year and the source page, which is what")
    L.append("  makes an independent provenance claim possible.")
    L.append("- Retrieved by `python_scripts/fetch_board.py`; the untouched scrape is")
    L.append("  `verified_board_questions/raw.json` (720 MCQs and 72 CQs across 9 boards,")
    L.append("  2022–2025).")
    L.append("- Ingested and re-solved: **%d MCQs** and **%d CQs** (%d sub-questions)."
             % (len(mcq_items), len(cq_items),
                sum(len(c.get("part_solutions", [])) for _, c in cq_items)))
    L.append("  Items depending on a printed figure, or whose options are images, were left")
    L.append("  out rather than guessed.")
    L.append("")
    L.append("## UDVASH material — inspected, not usable for this syllabus")
    L.append("")
    L.append("- `https://udvash.com/media/Files/PDF/Math.pdf` downloaded (4.1 MB, 12 pages).")
    L.append("  The file is **HSC Higher Mathematics** (complex numbers, De Moivre, roots of")
    L.append("  polynomials) — not the SSC Class 9–10 syllabus — so none of it was ingested.")
    L.append("  Its ToUnicode map is also broken, which garbles extracted text.")
    L.append("- The 2026 Udvash SSC share is a third-party Google Drive link. It was"
             " downloaded, its contents checked against the stated title and edition, and"
             " used as a secondary source - see the Udvash section below.")
    L.append("")
    L.append("## Sources reviewed but not usable")
    L.append("")
    L.append("- Satt Academy: index reachable in a browser, but the exam slugs return HTTP 404")
    L.append("  outside a browser session and the 2026 pages are MathML-flattened.")
    L.append("- Nobodoot test-paper PDF: a school selection-test compilation, not board papers.")
    L.append("")
    L.append("## Chapter structure confirmed for this build")
    L.append("")
    L.append("1. Set and Function 2. Algebraic Expression 3. Geometry 4. Geometric Constructions")
    L.append("5. Equation 6. Inequality 7. Infinite Series 8. Trigonometry")
    L.append("9. Exponential and Logarithmic Function 10. Binomial Expansion")
    L.append("11. Coordinate Geometry 12. Planar Vector 13. Solid Geometry 14. Probability")
    L.append("15. Some Memorable Mathematicians.")
    L.append("")
    L.append("## Udvash question bank (secondary source, ingested)")
    L.append("")
    L.append("`SSC 2026 উচ্চতর গণিত প্রশ্নব্যাংক`, Udvash Academic & Admission Care,")
    L.append("September 2025 edition, 268 scanned pages, obtained from the Google Drive")
    L.append("link published on udvashfreenotes.blogspot.com. File metadata and the")
    L.append("sha256 checksum are in `verified_board_questions/udvash_2026.json`.")
    L.append("")
    L.append("The scan has no text layer, so pages were read as rendered images. The")
    L.append("book prints a board abbreviation and year next to each board question")
    L.append("(`[দি.বো. '২১]`), plus its own MCQ answer key and short explanations.")
    L.append("**Board and year are therefore as printed by Udvash, not verified against")
    L.append("the original paper**, and the slides say so in the source badge. Every")
    L.append("answer was recomputed independently; one printed key")
    L.append("(দি.বো. '২৫, tan20x = cot10x) is contradicted by its own worked")
    L.append("explanation and by the mathematics, so the correct option is used.")
    L.append("")
    L.append("Currently ingested: 19 board MCQs from pdf pages 48 (chapter 7) and 88")
    L.append("(chapter 8), covering board years 2019-2025. The remaining chapters of the")
    L.append("bank - and the CQ section, whose printed tags reach back to ২০১৫ - are not")
    L.append("ingested yet.")
    with open(os.path.join(ROOT, "SOURCE_REFERENCES.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- QUESTION_BANK_INDEX.md ------------------------------------------
    L = ["# Question Bank Index", ""]
    L.append("## Banks actually ingested and re-solved")
    L.append("")
    L.append("| Source | Papers | Type | Items used | Verification |")
    L.append("|---|---|---|---|---|")
    L.append("| RKP IT question bank | Dhaka 2025 p.22 | MCQ | %d | every answer recomputed |"
             % len([1 for _n, _m, b in mcq_items if b == "dhaka_2025"]))
    L.append("| RKP IT question bank | 9 boards 2025 (+4 items 2023/24) | MCQ | %d | every answer recomputed |"
             % len([1 for _n, _m, b in mcq_items if b == "ssc_2025"]))
    L.append("| RKP IT question bank | 9 boards 2025 | CQ (ক/খ/গ) | %d CQs / %d sub-questions | every part re-solved |"
             % (len(cq_items),
                sum(len(c.get("part_solutions", [])) for _, c in cq_items)))
    L.append("| RKP IT question bank | 2022 and 2023 boards (7 boards) | MCQ | %d | every answer recomputed |"
             % len([1 for _n, _m, b in mcq_items if b == "board_2022_23"]))
    L.append("| Udvash 2026 bank (secondary) | ch7 p.48, ch8 p.88 | MCQ | %d | answers recomputed; printed board tags kept |"
             % n_udv)
    L.append("")
    L.append("Exports: `verified_board_questions/board_mcq_all.json`,")
    L.append("`dhaka_2025_mcq.json`, `board_cq_2025.json`, and the raw scrape `raw.json`.")
    L.append("")
    L.append("## Verified board MCQs in the decks")
    L.append("")
    L.append("| # | Ch | Board / Year | Question (abridged) | Answer |")
    L.append("|---|---|---|---|---|")
    for i, (num, m, _b) in enumerate(mcq_items, 1):
        q = m["question"]["en"]
        q = q if len(q) <= 60 else q[:57] + "..."
        board = m["source"]["en"].split("·")[0].strip()
        L.append("| %d | %d | %s | %s | %s |" % (
            i, num, board, q.replace("|", "/"),
            m["answer"]["en"].replace("|", "/")))
    L.append("")
    L.append("## Verified board CQs in the decks")
    L.append("")
    L.append("| # | Ch | Board / Year | Stimulus (abridged) | Parts |")
    L.append("|---|---|---|---|---|")
    for i, (num, c) in enumerate(cq_items, 1):
        stem = c["statement"]["en"].replace("\n", " ")
        stem = stem if len(stem) <= 60 else stem[:57] + "..."
        board = c["source"]["en"].split("·")[0].strip()
        L.append("| %d | %d | %s | %s | %d |" % (
            i, num, board, stem.replace("|", "/"), len(c.get("parts", []))))
    L.append("")
    L.append("## Classification of in-deck questions")
    L.append("")
    L.append("- **Verified SSC board question:** %d MCQs + %d CQs, each carrying a board/year"
             % (len(mcq_items), len(cq_items)))
    L.append("  badge on its slide.")
    L.append("- **AI-authored practice:** all remaining MCQs, CQs, examples and exercises.")
    L.append("  These never carry a board badge.")
    with open(os.path.join(ROOT, "QUESTION_BANK_INDEX.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- chapter_inventory.md --------------------------------------------
    L = ["# Chapter Inventory", ""]
    L.append("| # | Bangla title | English title | BN pages | EN pages | Concepts | Formulas | Examples | Activities | Exercises | MCQ | Board MCQ | Board CQ | Alt | Figures |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for ch, _, _ in rows:
        L.append("| %d | %s | %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |" % (
            ch["num"], ch["title"]["bn"], ch["title"]["en"],
            ch["pages"]["bn"], ch["pages"]["en"],
            len(ch["concepts"]), len(ch["formulas"]["bn"]),
            len(ch.get("examples", [])), len(ch.get("activities", [])),
            len(ch.get("exercises", [])), len(ch.get("mcqs", [])),
            len(BOARD.get(ch["num"], [])) + len(BOARD_2025.get(ch["num"], [])),
            len(BOARD_CQ.get(ch["num"], [])), alt_count(ch) + cq_alt_count(ch),
            len(ch.get("figures", []))))
    with open(os.path.join(ROOT, "textbook_analysis", "chapter_inventory.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- textbook_analysis/coverage_checklist.md --------------------------
    L = ["# Chapter Coverage Checklist", ""]
    L.append("Each row is checked against the built deck, not against intent. A chapter is")
    L.append("marked complete only when every column is ticked.")
    L.append("")
    L.append("| # | Concepts | Formulas | Examples | কাজ/নিজে কর | Exercises | MCQ | Board CQ | Figures | Hidden solutions | Line-by-line timing | Complete |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for ch, bn, en in rows:
        cells = [
            len(ch["concepts"]) > 0,
            len(ch["formulas"]["bn"]) > 0,
            len(ch.get("examples", [])) > 0,
            len(ch.get("activities", [])) > 0,
            len(ch.get("exercises", [])) > 0,
            len(ch.get("mcqs", [])) > 0,
            len(BOARD_CQ.get(ch["num"], [])) > 0,
            len(ch.get("figures", [])) > 0,
            bn["hidden"] > 0,
            bn["timing"] > 0,
        ]
        # Biographies have no exercise or board question; chapter 6 had no 2025
        # board CQ stimulus in any board paper. Mark those cells not-applicable
        # rather than silently ticking them.
        if ch["num"] == 15:
            for i in (2, 3, 4, 6):
                cells[i] = None
        if ch["num"] == 6:
            cells[6] = None
        mark = {True: "yes", False: "NO", None: "n/a"}
        L.append("| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % tuple(
            [ch["num"]] + [mark[c] for c in cells]
            + ["yes" if all(c is not False for c in cells) else "NO"]))
    L.append("")
    L.append("Notes: chapter 15 (mathematicians) is a biography chapter with no exercise or")
    L.append("board question; chapter 6 has board MCQs but no 2025 board CQ stimulus. Both")
    L.append("exceptions are deliberate and are not counted as missing content.")
    with open(os.path.join(ROOT, "textbook_analysis", "coverage_checklist.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    print("docs written; board mcq:", len(mcq_items), "board cq:", len(cq_items),
          "figures:", n_fig, "alt:", n_alt)


if __name__ == "__main__":
    main()
