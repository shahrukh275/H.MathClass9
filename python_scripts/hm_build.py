"""Orchestrator: turns bilingual chapter content dicts into the two editions."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from hm_deck import Deck
from pptx.util import Inches

BN_DIR = os.path.join(ROOT, "bangla_edition")
EN_DIR = os.path.join(ROOT, "english_edition")

T = {
    "bn": {
        "cover_sub": "অধ্যায়",
        "gen": "সাধারণ আলোচনা",
        "obj": "শিখনফল",
        "concepts": "মূল ধারণা ও সংজ্ঞা",
        "formulas": "সূত্র সংকলন",
        "figures": "চিত্র ও গ্রাফ",
        "examples": "উদাহরণ ও সমাধান",
        "exercises": "অনুশীলনীর সমাধান",
        "mcq": "বহুনির্বাচনি (MCQ) — বোর্ড-ধাঁচ",
        "cq": "সৃজনশীল প্রশ্ন (CQ) — বোর্ড-ধাঁচ",
        "alerts": "পরীক্ষকের ফাঁদ ও নম্বর বাঁচানোর সতর্কতা",
        "revision": "অধ্যায় পুনরালোচনা",
        "std": "প্রচলিত সমাধান",
        "alt": "বিকল্প সমাধান",
        "fast": "দ্রুততম পদ্ধতি",
        "show_std": "সমাধান দেখুন",
        "show_alt": "বিকল্প সমাধান",
        "show_fast": "দ্রুত পদ্ধতি",
        "start": "শুরু করুন",
        "done": "অধ্যায় সম্পন্ন",
    },
    "en": {
        "cover_sub": "Chapter",
        "gen": "Overview",
        "obj": "Learning Objectives",
        "concepts": "Core Concepts & Definitions",
        "formulas": "Formula Summary",
        "figures": "Diagrams & Graphs",
        "examples": "Worked Examples",
        "exercises": "Exercise Solutions",
        "mcq": "Multiple Choice (MCQ) — Board style",
        "cq": "Creative Questions (CQ) — Board style",
        "alerts": "Examiner Traps & Mark-Protection Alerts",
        "revision": "Chapter Revision",
        "std": "Standard Solution",
        "alt": "Alternative Solution",
        "fast": "Fastest Method",
        "show_std": "Show Solution",
        "show_alt": "Alternative",
        "show_fast": "Shortcut",
        "start": "Start",
        "done": "Chapter complete",
    },
}


def L(d, lang):
    return d[lang] if isinstance(d, dict) else d


def emit(deck, ch, lang, sibling):
    t = T[lang]
    deck.cover(("%s %s" % (t["cover_sub"], ch["num_bn" if lang == "bn" else "num_en"])))
    deck.menu_slide([])

    sections = []

    # Overview + objectives
    sec = deck.section_header(t["obj"], section="obj")
    sections.append((t["obj"], sec))
    obj = L(ch["objectives"], lang)
    items = [{"text": o, "size": 16, "space_after": 8} for o in obj]
    deck.bullets(t["obj"], obj, kicker=t["gen"])

    # Concepts
    if ch.get("concepts"):
        sec = deck.section_header(t["concepts"], section="concepts")
        sections.append((t["concepts"], sec))
        for c in ch["concepts"]:
            deck.bullets(L(c["title"], lang), L(c["points"], lang), kicker=t["concepts"])

    # Formulas
    if ch.get("formulas"):
        sec = deck.section_header(t["formulas"], section="formulas")
        sections.append((t["formulas"], sec))
        deck.formula_slide(t["formulas"], L(ch["formulas"], lang))

    # Diagrams
    if ch.get("figures"):
        sec = deck.section_header(t["figures"], section="figures")
        sections.append((t["figures"], sec))
        for fg in ch["figures"]:
            deck.figure(L(fg["title"], lang), os.path.join(ROOT, "diagrams", fg["img"]),
                        L(fg.get("caption"), lang) if fg.get("caption") else None,
                        kicker=t["figures"])

    # Examples
    if ch.get("examples"):
        sec = deck.section_header(t["examples"], section="examples")
        sections.append((t["examples"], sec))
        for ex in ch["examples"]:
            h = deck.question(L(ex["title"], lang), L(ex["statement"], lang),
                              L(ex.get("given"), lang) if ex.get("given") else None,
                              L(ex.get("ask"), lang) if ex.get("ask") else None,
                              kicker=L(ex["title"], lang))
            specs = []
            for key, lab, fill in (("std", t["show_std"], "2563EB"),
                                   ("alt", t["show_alt"], "0F172A"),
                                   ("fast", t["show_fast"], "F59E0B")):
                if ex.get(key):
                    d = L(ex[key], lang)
                    deck.solution(h, L(ex["title"], lang) + " — " + lab,
                                  d["steps"], d["answer"], kind=key)
                    specs.append((lab, key, fill))
            deck.add_reveal_buttons(h, specs)

    # Exercises
    if ch.get("exercises"):
        sec = deck.section_header(t["exercises"], section="exercises")
        sections.append((t["exercises"], sec))
        for ex in ch["exercises"]:
            h = deck.question(L(ex["title"], lang), L(ex["statement"], lang),
                              L(ex.get("given"), lang) if ex.get("given") else None,
                              L(ex.get("ask"), lang) if ex.get("ask") else None,
                              kicker=L(ex["title"], lang))
            specs = []
            for key, lab, fill in (("std", t["show_std"], "2563EB"),
                                   ("alt", t["show_alt"], "0F172A"),
                                   ("fast", t["show_fast"], "F59E0B")):
                if ex.get(key):
                    d = L(ex[key], lang)
                    deck.solution(h, L(ex["title"], lang) + " — " + lab,
                                  d["steps"], d["answer"], kind=key)
                    specs.append((lab, key, fill))
            deck.add_reveal_buttons(h, specs)

    # MCQs
    if ch.get("mcqs"):
        sec = deck.section_header(t["mcq"], section="mcq")
        sections.append((t["mcq"], sec))
        for m in ch["mcqs"]:
            deck.mcq(L(m["title"], lang), L(m["question"], lang),
                     L(m["options"], lang), L(m["answer"], lang),
                     L(m["solve"], lang), kicker=t["mcq"],
                     source=L(m["source"], lang) if m.get("source") else None)

    # CQs
    if ch.get("cqs"):
        sec = deck.section_header(t["cq"], section="cq")
        sections.append((t["cq"], sec))
        for c in ch["cqs"]:
            src = L(c["source"], lang) if c.get("source") else None
            parts = []
            for pt in c.get("parts") or []:
                parts.append({"key": pt["key"], "text": L(pt["text"], lang),
                              "marks": pt.get("marks")})
            h = deck.question(L(c["title"], lang), L(c["statement"], lang),
                              kicker=t["cq"], source=src, parts=parts or None)
            specs = []
            if c.get("part_solutions"):
                for ps in c["part_solutions"]:
                    d = L(ps, lang)
                    label = "(%s) %s" % (ps["kind"], t["show_std"])
                    deck.solution(h, "%s — (%s)" % (L(c["title"], lang), ps["kind"]),
                                  d["steps"], d["answer"], kind=ps["kind"],
                                  source=src)
                    specs.append((label, ps["kind"], "2563EB"))
            else:
                for key, lab, fill in (("std", t["show_std"], "2563EB"),
                                       ("alt", t["show_alt"], "0F172A"),
                                       ("fast", t["show_fast"], "F59E0B")):
                    if c.get(key):
                        d = L(c[key], lang)
                        deck.solution(h, L(c["title"], lang) + " — " + lab,
                                      d["steps"], d["answer"], kind=key)
                        specs.append((lab, key, fill))
            deck.add_reveal_buttons(h, specs)

    # Alerts
    if ch.get("alerts"):
        sec = deck.callout(t["alerts"], L(ch["alerts"], lang), kicker=t["alerts"])
        sections.append((t["alerts"], sec))

    # Revision
    if ch.get("revision"):
        sec = deck.section_header(t["revision"], section="revision")
        sections.append((t["revision"], sec))
        deck.bullets(t["revision"], L(ch["revision"], lang), kicker=t["revision"])

    # Completion
    stats = L(ch.get("stats"), lang) if ch.get("stats") else []
    deck.completion(stats)

    # Menu + cover start button
    deck.fill_menu(sections)
    cover = deck.records[0]["slide"]
    from hm_openxml import link_run_to_slide
    # find the start run on cover (first blue button) — re-link via new button
    deck._button(cover, Inches(1.25), Inches(5.25), Inches(3.5), Inches(0.7),
                 T[lang]["start"], "2563EB", "FFFFFF", target=deck.menu, size=15)

    deck.finalize()
    return deck


def build_all(chapters, only=None):
    os.makedirs(BN_DIR, exist_ok=True)
    os.makedirs(EN_DIR, exist_ok=True)
    made = []
    for ch in chapters:
        if only and ch["num"] not in only:
            continue
        n = "%02d" % ch["num"]
        bn_file = "HigherMath_Ch%02d_Bangla.pptx" % ch["num"]
        en_file = "HigherMath_Ch%02d_English.pptx" % ch["num"]
        d = Deck("bn", ch, "../english_edition/" + en_file)
        emit(d, ch, "bn", "../english_edition/" + en_file)
        d.save(os.path.join(BN_DIR, bn_file))
        d2 = Deck("en", ch, "../bangla_edition/" + bn_file)
        emit(d2, ch, "en", "../bangla_edition/" + bn_file)
        d2.save(os.path.join(EN_DIR, en_file))
        made.append((ch["num"], bn_file, en_file, len(d.records)))
        print("built ch%02d: %d slides x2 editions" % (ch["num"], len(d.records)))
    return made
