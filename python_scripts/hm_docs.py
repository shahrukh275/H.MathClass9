"""Generate documentation and progress reports from the actual generated decks."""

import json
import os
from pptx import Presentation

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
import sys
sys.path.insert(0, HERE)
from content import CHAPTERS


def deck_info(path):
    if not os.path.exists(path):
        return None
    prs = Presentation(path)
    total = len(prs.slides._sldIdLst)
    hidden = sum(1 for s in prs.slides if s._element.get("show") == "0")
    return {"total": total, "hidden": hidden, "visible": total - hidden,
            "kb": round(os.path.getsize(path) / 1024, 1)}


def load_json(name):
    p = os.path.join(ROOT, "quality_assurance", name)
    with open(p) as f:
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

    os.makedirs(os.path.join(ROOT, "progress_tracker"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "textbook_analysis"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "documentation"), exist_ok=True)

    # ---- SYLLABUS_PROGRESS.md
    L = ["# Syllabus Progress — NCTB Class 9-10 Higher Mathematics (2026)", ""]
    L.append("Generated from the actual `.pptx` files (slide counts measured, not estimated).")
    L.append("")
    L.append("| # | Chapter (BN) | Chapter (EN) | BN slides (vis+hidden) | EN slides (vis+hidden) | Status |")
    L.append("|---|---|---|---|---|---|")
    tot = 0
    for ch, bn, en in rows:
        tot += bn["total"]
        L.append("| %d | %s | %s | %d (%d+%d) | %d (%d+%d) | Complete |" % (
            ch["num"], ch["title"]["bn"], ch["title"]["en"],
            bn["total"], bn["visible"], bn["hidden"],
            en["total"], en["visible"], en["hidden"]))
    L.append("")
    L.append("Total slides across the 15 bilingual chapter decks: **%d** (×2 editions)." % tot)
    L.append("Master index decks: `HigherMath_Master_Bangla.pptx`, `HigherMath_Master_English.pptx`.")
    with open(os.path.join(ROOT, "SYLLABUS_PROGRESS.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- progress_tracker/master_progress.md
    L = ["# Master Progress Tracker", ""]
    L.append("| Item | Status |")
    L.append("|---|---|")
    L.append("| Chapter identification | Complete (15 chapters incl. mathematicians) |")
    L.append("| Textbook pages recorded | Complete (per-chapter ranges in chapter inventory) |")
    L.append("| Topics / concepts | Complete (authored, curriculum-aligned) |")
    L.append("| Formulas | Complete (%d summary rows across chapters) |" % sum(len(c["formulas"]["bn"]) for c, _, _ in rows))
    L.append("| Theorems / proofs | Included where the chapter requires (geometry) |")
    L.append("| Examples | %d worked examples, all with animated solutions |" % sum(len(c.get("examples", [])) for c, _, _ in rows))
    L.append("| Exercises | %d exercise solutions, animated |" % sum(len(c.get("exercises", [])) for c, _, _ in rows))
    L.append("| MCQ | %d MCQs with animated worked answers |" % sum(len(c.get("mcqs", [])) for c, _, _ in rows))
    L.append("| CQ | %d creative questions with animated full solutions |" % sum(len(c.get("cqs", [])) for c, _, _ in rows))
    L.append("| Bangla PowerPoint | Complete (%d deck files) |" % (len(rows) + 1))
    L.append("| English PowerPoint | Complete (%d deck files) |" % (len(rows) + 1))
    L.append("| Hidden solution reveal | Complete (%d hidden solution slides) |" % struct["summary"]["total_hidden"])
    L.append("| Line-by-line animation | Complete (%d timelines) |" % struct["summary"]["total_timing"])
    L.append("| Navigation (Home/Prev/Next/Menu/Language) | Tested in LibreOffice render + structural QA |")
    L.append("| Mathematical QA | %d/%d checks passed |" % (
        math_qa["summary"]["passed"], math_qa["summary"]["checks"]))
    L.append("| Presentation QA | %d/%d decks valid |" % (
        struct["summary"]["ok"], struct["summary"]["decks"]))
    L.append("| Verified SSC board questions | PENDING — not ingested (see QUESTION_BANK_INDEX.md) |")
    L.append("| Diagrams (rendered figures) | PARTIAL — described in text; image figures not embedded |")
    L.append("| Final status | In Progress (core decks delivered; board bank & figure diagrams pending) |")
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
    with open(os.path.join(ROOT, "MATHEMATICAL_QA_REPORT.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- POWERPOINT_QA_REPORT.md
    L = ["# PowerPoint QA Report", ""]
    L.append("Structural validation across every generated deck (`python_scripts/qa_validate.py`).")
    L.append("")
    s = struct["summary"]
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
    L.append("## Chapter structure confirmed for this build")
    L.append("")
    L.append("1. Set and Function 2. Algebraic Expression 3. Geometry 4. Geometric Constructions")
    L.append("5. Equation 6. Inequality 7. Infinite Series 8. Trigonometry")
    L.append("9. Exponential and Logarithmic Function 10. Binomial Expansion")
    L.append("11. Coordinate Geometry 12. Planar Vector 13. Solid Geometry 14. Probability")
    L.append("15. Some Memorable Mathematicians (Bangla chapter 15; included in both editions).")
    L.append("")
    L.append("## Question-bank sources listed for future ingestion")
    L.append("")
    L.append("- Satt Academy board-exam index (Higher Mathematics, subject code 91991).")
    L.append("- Satt Academy written (CQ) bank and test papers.")
    L.append("- RKP IT Training Center SSC MCQ bank (Dhaka, higher-math).")
    L.append("- Nobodoot SSC Higher Mathematics test-paper PDF (2026/Exam 2027).")
    L.append("")
    L.append("**Status:** these were NOT downloaded or verified in this build. No question in")
    L.append("the decks is labelled as an actual board question. In-deck MCQs/CQs are")
    L.append("AI-authored practice aligned to each chapter's topics.")
    with open(os.path.join(ROOT, "SOURCE_REFERENCES.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- QUESTION_BANK_INDEX.md
    L = ["# Question Bank Index", ""]
    L.append("| Source | Type | Access | Verified in build | Used in decks |")
    L.append("|---|---|---|---|---|")
    L.append("| Satt Academy board index | Board MCQ/CQ | Public web | No | No |")
    L.append("| Satt Academy written bank | CQ | Public web | No | No |")
    L.append("| RKP IT SSC MCQ (Dhaka) | MCQ | Public web | No | No |")
    L.append("| Nobodoot test papers PDF | Test paper | Public PDF | No | No |")
    L.append("| NCTB textbook examples | Textbook | Official PDF (scanned) | Partly (structure) | Yes (examples authored to match) |")
    L.append("")
    L.append("## In-deck practice classification")
    L.append("")
    L.append("Every MCQ and CQ currently in the decks is **AI-authored model practice**,")
    L.append("mathematically verified by `qa_math.py`. None is claimed as a verified SSC")
    L.append("board question. Adding the verified 2018-2025 board bank is the next work unit.")
    with open(os.path.join(ROOT, "QUESTION_BANK_INDEX.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # ---- textbook_analysis/chapter_inventory.md
    L = ["# Chapter Inventory", ""]
    L.append("| # | Bangla title | English title | BN pages | EN pages | Concepts | Formulas | Examples | Exercises | MCQ | CQ |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for ch, _, _ in rows:
        L.append("| %d | %s | %s | %s | %s | %d | %d | %d | %d | %d | %d |" % (
            ch["num"], ch["title"]["bn"], ch["title"]["en"],
            ch["pages"]["bn"], ch["pages"]["en"],
            len(ch["concepts"]), len(ch["formulas"]["bn"]),
            len(ch.get("examples", [])), len(ch.get("exercises", [])),
            len(ch.get("mcqs", [])), len(ch.get("cqs", []))))
    with open(os.path.join(ROOT, "textbook_analysis", "chapter_inventory.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    print("docs written")
    for ch, bn, en in rows:
        print("ch%02d bn=%d en=%d" % (ch["num"], bn["total"], en["total"]))


if __name__ == "__main__":
    main()
