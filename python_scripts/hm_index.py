"""Build the two Master Index decks that link to every chapter deck."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from pptx.util import Inches, Pt
from hm_deck import Deck
from hm_theme import HEADER, WHITE, CYAN, GOLD, CANVAS, TEXT, ROYAL, SOFT, MUTED
from content import CHAPTERS


def build(lang):
    other = ("../english_edition/HigherMath_Master_English.pptx"
             if lang == "bn" else "../bangla_edition/HigherMath_Master_Bangla.pptx")
    d = Deck(lang, {"title": {"bn": "মাস্টার সূচি", "en": "Master Index"}}, other)
    s, _ = d._new(section="index")
    d._bg(s, HEADER)
    d._rect(s, 0, 0, Inches(13.333), Inches(0.14), CYAN)
    title = ("সম্পূর্ণ NCTB উচ্চতর গণিত — অধ্যায় সূচি" if lang == "bn"
             else "Complete NCTB Higher Mathematics — Chapter Index")
    d._text(s, Inches(0.6), Inches(0.35), Inches(12), Inches(0.7),
            [{"text": title, "size": 26, "bold": True, "color": WHITE}])
    sub = ("ক্লাস ৯–১০ • ২০২৬ সংস্করণ • অধ্যায়ে ক্লিক করুন" if lang == "bn"
           else "Classes 9–10 • 2026 edition • click a chapter")
    d._text(s, Inches(0.6), Inches(1.0), Inches(12), Inches(0.4),
            [{"text": sub, "size": 14, "color": CYAN}])

    y = Inches(1.55)
    col_w = Inches(6.0)
    row_h = Inches(0.62)
    for i, ch in enumerate(CHAPTERS):
        col = i % 2
        row = i // 2
        x = Inches(0.6) + col * Inches(6.3)
        yy = y + row * row_h
        t = ch["title"][lang]
        num = ch["num_bn"] if lang == "bn" else str(ch["num"])
        label = ("অধ্যায় %s : %s" % (num, t)) if lang == "bn" else ("Chapter %s : %s" % (num, t))
        fname = "HigherMath_Ch%02d_%s.pptx" % (ch["num"], "Bangla" if lang == "bn" else "English")
        d._button(s, x, yy, col_w, Inches(0.5), label, WHITE, HEADER,
                  url=fname, size=12, border=ROYAL if col == 0 else GOLD)
    # language toggle
    d._button(s, Inches(0.6), Inches(6.6), Inches(3.2), Inches(0.5),
              "English Version >>" if lang == "bn" else "বাংলা ভার্সন >>",
              GOLD, HEADER, url=other, size=13)
    fname = "HigherMath_Master_%s.pptx" % ("Bangla" if lang == "bn" else "English")
    outdir = os.path.join(ROOT, "bangla_edition" if lang == "bn" else "english_edition")
    d.prs.save(os.path.join(outdir, fname))
    return fname


if __name__ == "__main__":
    print("built", build("bn"), "and", build("en"))
