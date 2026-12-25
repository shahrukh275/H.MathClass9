"""Structural QA for every generated deck.

Checks: reloadable PPTX, well-formed XML parts, 16:9 size, hidden solution
slides present, animation timelines present, and that every hlinkClick r:id
resolves to a real relationship.
"""

import glob
import json
import os
import re
import zipfile
from lxml import etree
from pptx import Presentation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
SW = 12192000
SH = 6858000
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"


def check_deck(path):
    res = {"file": os.path.relpath(path, ROOT), "ok": True, "errors": []}
    try:
        prs = Presentation(path)
        res["slides"] = len(prs.slides._sldIdLst)
        res["w"] = round(prs.slide_width / 914400, 3)
        res["h"] = round(prs.slide_height / 914400, 3)
    except Exception as e:
        res["ok"] = False
        res["errors"].append("reload: %s" % e)
        return res

    z = zipfile.ZipFile(path)
    names = z.namelist()
    xml_bad = []
    for nm in names:
        if nm.endswith(".xml") or nm.endswith(".rels"):
            try:
                etree.fromstring(z.read(nm))
            except Exception as e:
                xml_bad.append((nm, str(e)[:60]))
    if xml_bad:
        res["ok"] = False
        res["errors"].append("xml: %s" % xml_bad[:3])

    hidden = timing = 0
    bad_links = []
    out_of_bounds = []
    no_hide_button = []
    visible_to_hidden = {}
    hidden_refs = {}
    animated_visible = 0
    slide_info = {}
    for nm in names:
        m = re.match(r"ppt/slides/slide(\d+)\.xml$", nm)
        if not m:
            continue
        n = m.group(1)
        root = etree.fromstring(z.read(nm))
        is_hidden = root.get("show") == "0"
        if is_hidden:
            hidden += 1
        has_timing = root.find(P + "timing") is not None
        if has_timing:
            timing += 1
            if not is_hidden:
                animated_visible += 1
        # text of every run on the slide (for button-label assertions)
        words = " ".join((t.text or "") for t in root.iter(A + "t"))
        # shape bounds
        for xfrm in root.iter(A + "xfrm"):
            off = xfrm.find(A + "off")
            ext = xfrm.find(A + "ext")
            if off is None or ext is None:
                continue
            try:
                x, y = int(off.get("x")), int(off.get("y"))
                cx, cy = int(ext.get("cx")), int(ext.get("cy"))
            except (TypeError, ValueError):
                continue
            if (x < -10000 or y < -10000
                    or x + cx > SW + 10000 or y + cy > SH + 10000):
                out_of_bounds.append((nm, x, y, cx, cy))
        # collect hlink r:ids on this slide
        rels_nm = "ppt/slides/_rels/slide%s.xml.rels" % n
        rel_map = {}
        if rels_nm in names:
            for rel in etree.fromstring(z.read(rels_nm)):
                rel_map[rel.get("Id")] = (rel.get("Target") or "").split("/")[-1]
        for r in root.iter(A + "r"):
            rpr = r.find(A + "rPr")
            if rpr is None:
                continue
            h = rpr.find(A + "hlinkClick")
            if h is not None:
                rid = h.get(
                    "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                if rid not in rel_map:
                    bad_links.append((nm, rid))
                else:
                    tgt = rel_map[rid]
                    if tgt.startswith("slide") and tgt.endswith(".xml"):
                        if is_hidden:
                            hidden_refs.setdefault(tgt, set()).add(nm)
                        else:
                            visible_to_hidden.setdefault(nm, set()).add(tgt)
        slide_info[nm] = {"hidden": is_hidden, "text": words}
        if is_hidden and "লুকান" not in words and "Hide Solution" not in words:
            no_hide_button.append(nm)
    res["hidden"] = hidden
    res["timing"] = timing
    res["animated_visible"] = animated_visible
    if bad_links:
        res["ok"] = False
        res["errors"].append("bad hlinks: %s" % bad_links[:3])
    if out_of_bounds:
        res["ok"] = False
        res["errors"].append("shapes outside slide: %s" % out_of_bounds[:3])
    if no_hide_button:
        res["ok"] = False
        res["errors"].append("hidden slide without a Hide button: %s"
                             % no_hide_button[:3])
    hidden_names = {k.split("/")[-1] for k, v in slide_info.items() if v["hidden"]}
    unreachable = sorted(t for t in hidden_names
                         if not any(t in tgts for tgts in visible_to_hidden.values()))
    if unreachable:
        res["ok"] = False
        res["errors"].append("hidden slides not linked from any visible slide: %s"
                             % unreachable[:4])
    # a visible slide that offers a solution button must link to a hidden slide
    offers = [k for k, v in slide_info.items()
              if not v["hidden"]
              and ("সমাধান দেখুন" in v["text"] or "Show Solution" in v["text"]
                   or "Show Answer" in v["text"]
                   or "উত্তর ও সমাধান" in v["text"])]
    missing_btn = [k for k in offers if not visible_to_hidden.get(k)]
    if missing_btn:
        res["ok"] = False
        res["errors"].append("question slide with no solution link: %s"
                             % missing_btn[:4])
    res["question_slides"] = len(offers)
    res["reveal_links"] = sum(len(v) for v in visible_to_hidden.values())
    if (res["w"], res["h"]) != (13.333, 7.5):
        res["ok"] = False
        res["errors"].append("size %sx%s" % (res["w"], res["h"]))
    return res


def main():
    decks = sorted(glob.glob(os.path.join(ROOT, "bangla_edition", "*.pptx")))
    decks += sorted(glob.glob(os.path.join(ROOT, "english_edition", "*.pptx")))
    out = [check_deck(p) for p in decks]
    ok = sum(1 for r in out if r["ok"])
    summary = {"decks": len(out), "ok": ok, "failed": len(out) - ok,
               "total_slides": sum(r.get("slides", 0) for r in out),
               "total_hidden": sum(r.get("hidden", 0) for r in out),
               "total_timing": sum(r.get("timing", 0) for r in out),
               "total_animated_visible": sum(r.get("animated_visible", 0) for r in out),
               "question_slides": sum(r.get("question_slides", 0) for r in out),
               "reveal_links": sum(r.get("reveal_links", 0) for r in out)}
    os.makedirs(os.path.join(ROOT, "quality_assurance"), exist_ok=True)
    with open(os.path.join(ROOT, "quality_assurance", "structural_qa.json"), "w") as f:
        json.dump({"summary": summary, "decks": out}, f, indent=2, ensure_ascii=False)
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    for r in out:
        if not r["ok"]:
            print("FAIL", r["file"], r["errors"])
    return 0 if ok == len(out) else 1


if __name__ == "__main__":
    raise SystemExit(main())
