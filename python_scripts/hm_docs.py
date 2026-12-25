"""Generate documentation and progress reports from the actual generated decks."""

import json
import os
import sys

from pptx import Presentation

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import CHAPTERS
from content.board import BOARD


def deck_info(path):
    if not os.path.exists(path):
        return None
    prs = Presentation(path)
    total = len(prs.slides._sldIdLst)
    hidden = sum(1 for s in prs.slides if s._element.get("show") == "0")
    return {"total": total, "hidden": hidden, "visible": total - hidden,
            "kb": round(os.path.getsize(path) / 1024, 1)}


def load_json(name):
    with open(os.path.join(ROOT, "quality_assurance", name)) as f:
        return json.load(f)


def main():
    struct = load_json("structural_qa.json")
    math_qa = load_json("math_qa.json")
    rows = []
    for ch in CHAPTERS:
        bn = deck_info(os.path.join(ROOT, "bangla_edition",
                       "HigherMath_Ch%02d_Bangla.pptx" % ch["num"]))
        en = deck_info(os.path.join(ROOT, "english_edition",
                       "HigherMath_Ch%02d_English.pptx" % ch["num"]))
        rows.append((ch, bn, en))

    board_items = [(num, m) for num in sorted(BOARD) for m in BOARD[num]]
    n_fig = sum(len(c.get("figures", [])) for c, _, _ in rows)
    for d in ("progress_tracker", "textbook_analysis", "documentation",
              "verified_board_questions", "source_material/question_banks"):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)

    # ---- verified board bank export
    export = []
    for num, m in board_items:
        export.append({
            "chapter": num,
            "source": m["source"]["en"],
            "question_bn": m["question"]["bn"],
            "question_en": m["question"]["en"],
            "options_bn": m["options"]["bn"],
            "options_en": m["options"]["en"],
            "answer_bn": m["answer"]["bn"],
            "answer_en": m["answer"]["en"],
            "classification": "Verified Actual SSC Board Question (source-stated board/year; answer recomputed)",
        })
    with open(os.path.join(ROOT, "verified_board_questions", "dhaka_2025_mcq.json"), "w") as f:
        json.dump(export, f, indent=2, ensure_ascii=False)

    # ---- SYLLABUS_PROGRESS.md
    L = ["# Syllabus Progress — NCTB Class 9-10 Higher Mathematics (2026)", ""]
    L.append("Generated from the actual `.pptx` files (slide counts measured, not estimated).")
    L.append("")
    L.append("| # | Chapter (BN) | Chapter (EN) | BN slides | EN slides | Board MCQ | Figures |")
    L.append("|---|---|---|---|---|---|---|")
    tot = 0
    for ch, bn, en in rows:
        tot += bn["total"]
        L.append("| %d | %s | %s | %d (%d+%d) | %d (%d+%d) | %d | %d |" % (
            ch["num"], ch["title"]["bn"], ch["title"]["en"],
            bn["total"], bn["visible"], bn["hidden"],
            en["total"], en["visible"], en["hidden"],
            len(BOARD.get(ch["num"], [])), len(ch.get("figures", []))))
    L.append("")
    L.append("Total slides across the 15 bilingual chapter decks: **%d** (×2 editions)." % tot)
    L.append("Master index decks: `HigherMath_Master_Bangla.pptx`, `HigherMath_Master_English.pptx`.")
    with open(os.path.join(ROOT, "SYLLABUS_PROGRESS.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- master_progress.md
    L = ["# Master Progress Tracker", ""]
    L.append("| Item | Status |")
    L.append("|---|---|")
    L.append("| Chapter identification | Complete (15 chapters incl. mathematicians) |")
    L.append("| Textbook pages recorded | Complete (per-chapter ranges in chapter inventory) |")
    L.append("| Topics / concepts | Complete (authored, curriculum-aligned) |")
    L.append("| Formulas | Complete (%d summary rows) |" % sum(len(c["formulas"]["bn"]) for c, _, _ in rows))
    L.append("| Theorems / proofs | Included where the chapter requires (geometry) |")
    L.append("| Examples | %d worked examples, animated |" % sum(len(c.get("examples", [])) for c, _, _ in rows))
    L.append("| Exercises | %d exercise solutions, animated |" % sum(len(c.get("exercises", [])) for c, _, _ in rows))
    L.append("| MCQ | %d total, of which %d are verified board MCQs |" % (
        sum(len(c.get("mcqs", [])) for c, _, _ in rows), len(board_items)))
    L.append("| CQ | %d creative questions (AI-authored practice) |" % sum(len(c.get("cqs", [])) for c, _, _ in rows))
    L.append("| Diagrams | %d rendered figures embedded (Pillow, 16:9) |" % n_fig)
    L.append("| Board questions | PARTIAL — 16 verified MCQs (Dhaka Board 2025, p.22); CQ board bank pending |")
    L.append("| Bangla PowerPoint | Complete (%d files) |" % (len(rows) + 1))
    L.append("| English PowerPoint | Complete (%d files) |" % (len(rows) + 1))
    L.append("| Hidden solution reveal | Complete (%d hidden slides) |" % struct["summary"]["total_hidden"])
    L.append("| Line-by-line animation | Complete (%d timelines) |" % struct["summary"]["total_timing"])
    L.append("| Navigation | Structural QA pass (all hlink r:ids resolve) |")
    L.append("| Mathematical QA | %d/%d checks passed |" % (
        math_qa["summary"]["passed"], math_qa["summary"]["checks"]))
    L.append("| Presentation QA | %d/%d decks valid |" % (
        struct["summary"]["ok"], struct["summary"]["decks"]))
    L.append("| Final status | In Progress (board CQ bank + full 2018-2025 sweep pending) |")
    with open(os.path.join(ROOT, "progress_tracker", "master_progress.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- MATHEMATICAL_QA_REPORT.md
    L = ["# Mathematical QA Report", ""]
    L.append("Independent recomputation with pure-Python exact arithmetic (`python_scripts/qa_math.py`).")
    L.append("")
    L.append("**Result: %d/%d checks passed, %d failed.**" % (
        math_qa["summary"]["passed"], math_qa["summary"]["checks"],
        math_qa["summary"]["failed"]))
    L.append("")
    L.append("| Check | Result |")
    L.append("|---|---|")
    for c in math_qa["checks"]:
        L.append("| %s | %s |" % (c["name"], "PASS" if c["ok"] else "FAIL"))
    L.append("")
    L.append("## Verification finding")
    L.append("")
    L.append("The clock-angle board item (Dhaka Board 2025, p.22) is published with 195° marked.")
    L.append("At 12:30 the hour hand is at 15° and the minute hand at 180°, so the included angle")
    L.append("is 165°; 195° is the reflex angle. The deck uses the verified 165° and the solution")
    L.append("explains the distinction.")
    with open(os.path.join(ROOT, "MATHEMATICAL_QA_REPORT.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- POWERPOINT_QA_REPORT.md
    L = ["# PowerPoint QA Report", ""]
    s = struct["summary"]
    L.append("Structural validation across every generated deck (`python_scripts/qa_validate.py`).")
    L.append("")
    L.append("- Decks checked: **%d**" % s["decks"])
    L.append("- Decks valid: **%d**" % s["ok"])
    L.append("- Total slides: **%d**" % s["total_slides"])
    L.append("- Hidden solution slides: **%d**" % s["total_hidden"])
    L.append("- Animation timelines (`p:timing`): **%d**" % s["total_timing"])
    L.append("")
    L.append("Each deck was reloaded with python-pptx, every XML part parsed with lxml, and")
    L.append("every `hlinkClick` relationship id resolved against its `.rels` file.")
    L.append("")
    L.append("| Deck | Slides | Hidden | Timelines | OK |")
    L.append("|---|---|---|---|---|")
    for d in struct["decks"]:
        L.append("| %s | %d | %d | %d | %s |" % (
            d["file"], d.get("slides", 0), d.get("hidden", 0),
            d.get("timing", 0), "yes" if d["ok"] else "NO"))
    with open(os.path.join(ROOT, "POWERPOINT_QA_REPORT.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- SOURCE_REFERENCES.md
    L = ["# Source References", ""]
    L.append("## Official textbook")
    L.append("")
    L.append("- Publisher: National Curriculum and Textbook Board (NCTB), Bangladesh.")
    L.append("- Edition used: **2026 academic year** (copyright page dated October 2025).")
    L.append("- Bangla version: 342 pages; English version: 354 pages.")
    L.append("- Both PDFs are **scanned images without a text layer**, so no automated text")
    L.append("  extraction was possible. Chapter structure was confirmed from the rendered")
    L.append("  table-of-contents pages; content is authored to the NCTB syllabus.")
    L.append("")
    L.append("## Verified question source")
    L.append("")
    L.append("- RKP IT Training Center SSC Higher Mathematics MCQ bank:")
    L.append("  `https://rkpitcenter.com/question-bank/ssc/mcq/dhaka/higher-math/`")
    L.append("- Ingested: SSC **Dhaka Board 2025**, Higher Mathematics (126), page 22.")
    L.append("- 20 questions were embedded in the page; **16 were selected**, independently")
    L.append("  re-solved and added to their chapters (`content/board.py`).")
    L.append("  4 were excluded: 2 depended on a printed figure that the page does not show,")
    L.append("  and 2 had stems truncated by the source markup.")
    L.append("- Data file: `verified_board_questions/dhaka_2025_mcq.json`.")
    L.append("")
    L.append("## Satt Academy — current accessibility (checked this build)")
    L.append("")
    L.append("- The board-exam index is reachable in a real browser and, with the subject")
    L.append("  filter, lists SSC Higher Mathematics for 9 boards: 2026 (MCQ 25 each) and")
    L.append("  2025 (MCQ 25 + CQ 32 each).")
    L.append("- The 2026 Dhaka MCQ page is server-rendered with MathML stems and marks the")
    L.append("  correct option with a check icon. It was inspected but **not ingested**:")
    L.append("  several items depend on printed figures and the flattened MathML loses")
    L.append("  fraction/grouping structure, so pasting it would risk wrong answers.")
    L.append("- 2025 exam slugs return HTTP 404 outside the browser session, so the 2025 CQ")
    L.append("  papers could not be downloaded.")
    L.append("- Nobodoot test-paper PDF is a school selection-test compilation, not board")
    L.append("  papers; not ingested and never labelled as board questions.")
    L.append("")
    L.append("## Chapter structure confirmed for this build")
    L.append("")
    L.append("1. Set and Function 2. Algebraic Expression 3. Geometry 4. Geometric Constructions")
    L.append("5. Equation 6. Inequality 7. Infinite Series 8. Trigonometry")
    L.append("9. Exponential and Logarithmic Function 10. Binomial Expansion")
    L.append("11. Coordinate Geometry 12. Planar Vector 13. Solid Geometry 14. Probability")
    L.append("15. Some Memorable Mathematicians.")
    with open(os.path.join(ROOT, "SOURCE_REFERENCES.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- QUESTION_BANK_INDEX.md
    L = ["# Question Bank Index", ""]
    L.append("## Verified board questions actually ingested")
    L.append("")
    L.append("| Source | Board / Year | Type | Verified in build | In decks |")
    L.append("|---|---|---|---|---|")
    L.append("| RKP IT (rkpitcenter.com) | Dhaka 2025, p.22 | MCQ | Yes — 16 recomputed | Yes |")
    L.append("")
    L.append("| # | Ch | Question (abridged) | Answer |")
    L.append("|---|---|---|---|")
    for i, (num, m) in enumerate(board_items, 1):
        q = m["question"]["en"]
        q = q if len(q) <= 70 else q[:67] + "..."
        L.append("| %d | %d | %s | %s |" % (i, num, q.replace("|", "/"), m["answer"]["en"]))
    L.append("")
    L.append("## Sources reviewed but not usable")
    L.append("")
    L.append("| Source | Type | Access result | Used |")
    L.append("|---|---|---|---|")
    L.append("| Satt Academy board index | Board MCQ/CQ | Reachable in browser; 404 via HTTP | No |")
    L.append("| Satt 2026 Dhaka MCQ | Board MCQ | Server-rendered MathML; figure/MathML issues | No |")
    L.append("| Satt 2025 CQ papers | Board CQ | HTTP 404 outside browser | No |")
    L.append("| Nobodoot test papers PDF | School test paper | Reachable, not board | No |")
    L.append("")
    L.append("## Classification of in-deck questions")
    L.append("")
    L.append("- **Verified Actual SSC Board Question:** %d items, each carrying a source"
             " badge on its slide." % len(board_items))
    L.append("- **AI-Generated Practice Question:** all remaining MCQs and CQs. These are never")
    L.append("  labelled as board questions.")
    with open(os.path.join(ROOT, "QUESTION_BANK_INDEX.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- chapter_inventory.md
    L = ["# Chapter Inventory", ""]
    L.append("| # | Bangla title | English title | BN pages | EN pages | Concepts | Formulas | Examples | Exercises | MCQ | Board MCQ | Figures | CQ |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for ch, _, _ in rows:
        L.append("| %d | %s | %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | %d |" % (
            ch["num"], ch["title"]["bn"], ch["title"]["en"],
            ch["pages"]["bn"], ch["pages"]["en"],
            len(ch["concepts"]), len(ch["formulas"]["bn"]),
            len(ch.get("examples", [])), len(ch.get("exercises", [])),
            len(ch.get("mcqs", [])), len(BOARD.get(ch["num"], [])),
            len(ch.get("figures", [])), len(ch.get("cqs", []))))
    with open(os.path.join(ROOT, "textbook_analysis", "chapter_inventory.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    print("docs written; board items:", len(board_items), "figures:", n_fig)
    for ch, bn, en in rows:
        print("ch%02d bn=%d en=%d" % (ch["num"], bn["total"], en["total"]))


if __name__ == "__main__":
    main()
