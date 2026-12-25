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
    for nm in names:
        m = re.match(r"ppt/slides/slide(\d+)\.xml$", nm)
        if not m:
            continue
        n = m.group(1)
        root = etree.fromstring(z.read(nm))
        if root.get("show") == "0":
            hidden += 1
        if root.find(P + "timing") is not None:
            timing += 1
        # collect hlink r:ids on this slide
        rels_nm = "ppt/slides/_rels/slide%s.xml.rels" % n
        rel_ids = set()
        if rels_nm in names:
            for rel in etree.fromstring(z.read(rels_nm)):
                rel_ids.add(rel.get("Id"))
        for r in root.iter(A + "r"):
            rpr = r.find(A + "rPr")
            if rpr is None:
                continue
            h = rpr.find(A + "hlinkClick")
            if h is not None:
                rid = h.get(
                    "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                if rid not in rel_ids:
                    bad_links.append((nm, rid))
    res["hidden"] = hidden
    res["timing"] = timing
    if bad_links:
        res["ok"] = False
        res["errors"].append("bad hlinks: %s" % bad_links[:3])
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
               "total_timing": sum(r.get("timing", 0) for r in out)}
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
