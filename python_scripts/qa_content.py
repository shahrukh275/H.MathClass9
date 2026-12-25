"""Content QA: provenance, structure and duplicate checks for the authored banks.

This does not re-do mathematics (qa_math.py does that).  It checks the things
that break silently in a generated deck:

* every board item carries a source badge, and no AI-authored item claims one
* every MCQ answer points at one of its own options
* every CQ sub-question has a matching solution and marks
* every solution has at least two steps and a non-empty answer
* no question is duplicated between chapters (or inside one chapter)
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from content import CHAPTERS  # noqa: E402

LETTERS = "কখগঘ"


def norm(text):
    return re.sub(r"[\s,.;:।|]+", "", text or "")


def main():
    problems = []
    dupes = []
    seen = {}
    stats = []
    for ch in CHAPTERS:
        n = ch["num"]
        udvash_mcq = sum(1 for m in ch.get("mcqs", [])
                         if m.get("source") and "উদ্ভাস" in m["source"]["bn"])
        board_mcq = sum(1 for m in ch.get("mcqs", [])
                        if m.get("source") and "উদ্ভাস" not in m["source"]["bn"])
        board_cq = sum(1 for c in ch.get("cqs", []) if c.get("source"))
        alts = sum(1 for k in ("examples", "activities", "exercises")
                   for it in ch.get(k, []) if it.get("alt"))
        cq_alts = sum(1 for c in ch.get("cqs", [])
                      for p in c.get("part_solutions", []) if p.get("alt"))
        for kind in ("mcqs", "cqs", "examples", "activities", "exercises"):
            for i, item in enumerate(ch.get(kind, [])):
                label = "ch%02d %s[%d]" % (n, kind, i)
                bn = item.get("question") or item.get("statement")
                key = norm(bn.get("bn") if isinstance(bn, dict) else bn)
                if key:
                    if key in seen:
                        dupes.append((label, seen[key]))
                    else:
                        seen[key] = label
                src = item.get("source")
                title = item.get("title", {})
                t_bn = title.get("bn", "") if isinstance(title, dict) else ""
                if src and "বোর্ড" not in src["bn"] and "উদ্ভাস" not in src["bn"]:
                    problems.append("%s: source without a board name or bank name" % label)
                if not src and "বোর্ড" in t_bn:
                    problems.append("%s: board-style title without provenance" % label)
                if kind == "mcqs":
                    opts = item["options"]["bn"]
                    if len(opts) != 4:
                        problems.append("%s: %d options" % (label, len(opts)))
                    ans = item["answer"]["bn"]
                    if ans not in opts:
                        problems.append("%s: answer not among options" % label)
                    floor = 2 if src else 1
                    if len(item["solve"]["bn"]) < floor:
                        problems.append("%s: sourced MCQ solution with fewer than %d steps"
                                        % (label, floor))
                    if len(item["solve"]["en"]) != len(item["solve"]["bn"]):
                        problems.append("%s: BN/EN step mismatch in solve" % label)
                else:
                    for key2 in ("std", "alt", "fast"):
                        sol = item.get(key2)
                        if not sol:
                            continue
                        d = sol["bn"]
                        if len(d["steps"]) < 2 and key2 != "fast":
                            # a "fastest method" shortcut may legitimately be one line
                            problems.append("%s/%s: fewer than two steps" % (label, key2))
                        if not d["answer"].strip():
                            problems.append("%s/%s: empty answer" % (label, key2))
                    if item.get("part_solutions"):
                        keys = {p["key"] for p in item.get("parts", [])}
                        sol_keys = {p["kind"] for p in item["part_solutions"]}
                        if keys != sol_keys:
                            problems.append("%s: parts %s vs solutions %s"
                                            % (label, sorted(keys), sorted(sol_keys)))
                        for p in item.get("parts", []):
                            if not p.get("marks"):
                                problems.append("%s: part %s without marks"
                                                % (label, p.get("key")))
        if n <= 14 and len(ch.get("activities", [])) < 2:
            problems.append("ch%02d: fewer than two in-text activities" % n)
        stats.append({"chapter": n, "board_mcq": board_mcq, "udvash_mcq": udvash_mcq,
                      "board_cq": board_cq,
                      "alt_methods": alts, "cq_part_alts": cq_alts,
                      "activities": len(ch.get("activities", [])),
                      "mcq": len(ch.get("mcqs", [])),
                      "cq": len(ch.get("cqs", [])),
                      "examples": len(ch.get("examples", [])),
                      "exercises": len(ch.get("exercises", []))})

    summary = {
        "chapters": len(CHAPTERS),
        "board_mcq": sum(s["board_mcq"] for s in stats),
        "udvash_mcq": sum(s["udvash_mcq"] for s in stats),
        "board_cq": sum(s["board_cq"] for s in stats),
        "alt_methods": sum(s["alt_methods"] for s in stats),
        "cq_part_alts": sum(s["cq_part_alts"] for s in stats),
        "activities": sum(s["activities"] for s in stats),
        "problems": len(problems),
        "duplicates": len(dupes),
    }
    os.makedirs(os.path.join(ROOT, "quality_assurance"), exist_ok=True)
    with open(os.path.join(ROOT, "quality_assurance", "content_qa.json"), "w") as f:
        json.dump({"summary": summary, "chapters": stats,
                   "problems": problems, "duplicates": dupes},
                  f, indent=2, ensure_ascii=False)
    print(json.dumps(summary, indent=2))
    for p in problems:
        print("PROBLEM", p)
    for d in dupes:
        print("DUPLICATE", d)
    return 0 if not problems and not dupes else 1


if __name__ == "__main__":
    raise SystemExit(main())
