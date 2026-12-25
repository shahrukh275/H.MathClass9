"""Deck builder: premium 16:9 layouts, navigation, interactive reveal buttons
and line-by-line animation, for one chapter in one language."""

import re
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

from hm_theme import (
    SLIDE_W, SLIDE_H, FONTS, SIZE, NAV_H,
    CANVAS, HEADER, ROYAL, CYAN, WHITE, TEXT, BORDER, GOLD,
    GREEN_BG, GREEN, RED_BG, RED, MUTED, SOFT,
)
from hm_openxml import (
    link_run_to_slide, link_run_external, mark_hidden, animate_click_sequence,
    animate_paragraph_sequence,
)


def _rgb(h):
    return RGBColor.from_string(h)


class Deck:
    def __init__(self, lang, chapter, sibling_file):
        self.lang = lang
        self.ch = chapter
        self.sibling = sibling_file  # other-language deck filename
        self.prs = Presentation()
        t = chapter["title"]
        self.title_str = t[lang] if isinstance(t, dict) else t
        self.prs.slide_width = SLIDE_W
        self.prs.slide_height = SLIDE_H
        self.blank = self.prs.slide_layouts[6]
        self.records = []  # {slide, hidden, section, back, next_override}
        self.menu = None

    # ---- primitive helpers ------------------------------------------------
    def _new(self, hidden=False, section="", back=None):
        s = self.prs.slides.add_slide(self.blank)
        rec = {"slide": s, "hidden": hidden, "section": section,
               "back": back, "next_override": None}
        self.records.append(rec)
        if hidden:
            mark_hidden(s)
        return s, rec

    def _bg(self, slide, color=CANVAS):
        f = slide.background.fill
        f.solid()
        f.fore_color.rgb = _rgb(color)

    def _rect(self, slide, x, y, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE,
              line_w=1.0, radius=None):
        sp = slide.shapes.add_shape(shape, x, y, w, h)
        if fill is None:
            sp.fill.background()
        else:
            sp.fill.solid()
            sp.fill.fore_color.rgb = _rgb(fill)
        if line is None:
            sp.line.fill.background()
        else:
            sp.line.color.rgb = _rgb(line)
            sp.line.width = Pt(line_w)
        sp.shadow.inherit = False
        if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
            try:
                sp.adjustments[0] = radius
            except Exception:
                pass
        return sp

    BN_SPLIT = re.compile(r"([\u0980-\u09FF\u0964\u0965\u200c\u200d]+)")

    def _font(self, run, size, bold=False, color=TEXT, italic=False, bn=None):
        f = run.font
        f.size = Pt(size)
        f.bold = bold
        f.italic = italic
        f.color.rgb = _rgb(color)
        if bn is None:
            bn = bool(re.match(r"[\u0980-\u09FF]", run.text or ""))
        face = FONTS["bn"] if bn else FONTS["en"]
        rpr = run._r.get_or_add_rPr()
        for tag in ("a:latin", "a:ea", "a:cs"):
            if rpr.find(qn(tag)) is not None:
                rpr.remove(rpr.find(qn(tag)))
        for tag in ("a:latin", "a:ea", "a:cs"):
            rpr.append(rpr.makeelement(qn(tag), {"typeface": face}))
        rpr.set("lang", "bn-BD" if bn else "en-US")
        rpr.set("altLang", "en-US" if bn else "bn-BD")

    def _add_runs(self, p, text, size, bold=False, color=TEXT, italic=False):
        """Split mixed Bengali/Latin text into script-pure runs and style them.

        Returns the list of runs so callers can attach hyperlinks to each.
        """
        if not isinstance(text, str):
            text = str(text)
        runs = []
        for part in self.BN_SPLIT.split(text):
            if part == "":
                continue
            r = p.add_run()
            r.text = part
            bn = bool(re.match(r"[\u0980-\u09FF]", part))
            self._font(r, size, bold, color, italic, bn=bn)
            runs.append(r)
        return runs

    def _text(self, slide, x, y, w, h, items, anchor=MSO_ANCHOR.TOP,
              align=PP_ALIGN.LEFT, wrap=True):
        tb = slide.shapes.add_textbox(x, y, w, h)
        tf = tb.text_frame
        tf.word_wrap = wrap
        tf.vertical_anchor = anchor
        tf.margin_left = Inches(0.05)
        tf.margin_right = Inches(0.05)
        tf.margin_top = Inches(0.02)
        tf.margin_bottom = Inches(0.02)
        first = True
        for it in items:
            if isinstance(it, str):
                it = {"text": it}
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.alignment = it.get("align", align)
            if it.get("space_before") is not None:
                p.space_before = Pt(it["space_before"])
            if it.get("space_after") is not None:
                p.space_after = Pt(it["space_after"])
            if it.get("line_spacing"):
                p.line_spacing = it["line_spacing"]
            runs = it["text"] if isinstance(it["text"], list) else [(it["text"], {})]
            for rt, ro in runs:
                self._add_runs(p, rt,
                               ro.get("size", it.get("size", SIZE["body"])),
                               ro.get("bold", it.get("bold", False)),
                               ro.get("color", it.get("color", TEXT)),
                               ro.get("italic", it.get("italic", False)))
        return tb

    def _button(self, slide, x, y, w, h, label, fill, text_color=WHITE,
                target=None, url=None, size=SIZE["small"], border=None):
        sp = self._rect(slide, x, y, w, h, fill, line=border,
                        shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
        tf = sp.text_frame
        tf.word_wrap = False
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = Inches(0.03)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        for r in self._add_runs(p, label, size, True, text_color):
            r.font.underline = False
            if target is not None:
                link_run_to_slide(r, target)
            elif url is not None:
                link_run_external(r, url)
        return sp

    # ---- shared chrome ----------------------------------------------------
    def _header(self, slide, title, kicker=None, accent=CYAN):
        self._rect(slide, 0, 0, SLIDE_W, Inches(1.0), HEADER)
        self._rect(slide, 0, Inches(1.0), SLIDE_W, Inches(0.06), accent)
        if kicker:
            self._text(slide, Inches(0.5), Inches(0.1), Inches(9.2), Inches(0.32),
                       [{"text": kicker, "size": 12, "bold": True, "color": CYAN}])
            ty = Inches(0.36)
        else:
            ty = Inches(0.2)
        self._text(slide, Inches(0.5), ty, Inches(11.5), Inches(0.6),
                   [{"text": title, "size": SIZE["h1"], "bold": True, "color": WHITE}])

    def _page(self, slide, n):
        self._text(slide, SLIDE_W - Inches(1.15), SLIDE_H - Inches(0.97),
                   Inches(0.9), Inches(0.3),
                   [{"text": str(n), "size": 11, "color": MUTED,
                     "align": PP_ALIGN.RIGHT}])

    def _nav(self, slide, prev, nxt, solution_back=None):
        y = SLIDE_H - NAV_H - Inches(0.06)
        home = self.records[0]["slide"]
        self._button(slide, Inches(0.45), y, Inches(1.05), Inches(0.38),
                     "Home", SOFT, HEADER, target=home, size=10)
        if prev is not None:
            self._button(slide, Inches(1.62), y, Inches(1.15), Inches(0.38),
                         "< " + ("আগ" if self.lang == "bn" else "Prev"),
                         SOFT, HEADER, target=prev, size=10)
        if nxt is not None:
            self._button(slide, Inches(2.85), y, Inches(1.15), Inches(0.38),
                         ("পর" if self.lang == "bn" else "Next") + " >",
                         ROYAL, WHITE, target=nxt, size=10)
        if self.menu is not None:
            self._button(slide, Inches(4.08), y, Inches(1.6), Inches(0.38),
                         ("অধ্যায় সূচি" if self.lang == "bn" else "Menu"),
                         HEADER, WHITE, target=self.menu, size=10)
        if solution_back is not None:
            self._button(slide, Inches(6.0), y, Inches(2.15), Inches(0.38),
                         "সমাধান লুকান" if self.lang == "bn" else "Hide Solution",
                         GREEN, WHITE, target=solution_back, size=10)
        other = "English >>" if self.lang == "bn" else "বাংলা >>"
        self._button(slide, SLIDE_W - Inches(2.05), y, Inches(1.55), Inches(0.38),
                     other, GOLD, HEADER, url=self.sibling, size=10)

    def finalize(self):
        visible = [r for r in self.records if not r["hidden"]]
        pos = {id(r["slide"]): i for i, r in enumerate(visible)}
        for i, r in enumerate(self.records):
            s = r["slide"]
            if r["hidden"]:
                prev = r.get("back")
                nxt = r.get("next_override")
                if nxt is None and prev is not None:
                    j = pos.get(id(prev))
                    if j is not None and j + 1 < len(visible):
                        nxt = visible[j + 1]["slide"]
            else:
                j = pos[id(s)]
                prev = visible[j - 1]["slide"] if j > 0 else None
                nxt = visible[j + 1]["slide"] if j + 1 < len(visible) else None
            self._page(s, i + 1)
            self._nav(s, prev, nxt,
                      solution_back=(r.get("back") if r["hidden"] else None))
            done = (pos.get(id(s), 0) + 1) / max(1, len(visible))
            self._rect(s, Inches(8.35), SLIDE_H - Inches(0.47), Inches(2.45),
                       Inches(0.10), SOFT)
            self._rect(s, Inches(8.35), SLIDE_H - Inches(0.47),
                       Inches(max(0.05, 2.45 * done)), Inches(0.10), ROYAL)

    # ---- slide types ------------------------------------------------------
    def cover(self, subtitle):
        s, _ = self._new(section="cover")
        self._bg(s, HEADER)
        self._rect(s, 0, 0, SLIDE_W, Inches(0.16), CYAN)
        self._rect(s, Inches(0.9), Inches(1.5), Inches(0.12), Inches(2.0), GOLD)
        self._text(s, Inches(1.25), Inches(1.35), Inches(10.5), Inches(0.6),
                   [{"text": "NCTB ২০২৬" if self.lang == "bn" else "NCTB 2026",
                     "size": 18, "bold": True, "color": CYAN}])
        self._text(s, Inches(1.25), Inches(1.95), Inches(10.8), Inches(1.9),
                   [{"text": self.title_str, "size": SIZE["cover"],
                     "bold": True, "color": WHITE, "line_spacing": 1.02}])
        self._text(s, Inches(1.25), Inches(3.75), Inches(10.5), Inches(0.6),
                   [{"text": subtitle, "size": 20, "color": SOFT}])
        if self.lang == "bn":
            self._text(s, Inches(1.25), Inches(4.45), Inches(10.5), Inches(0.4),
                       [{"text": "উচ্চতর গণিত • নবম–দশম শ্রেণি", "size": 16, "color": CYAN}])
        else:
            self._text(s, Inches(1.25), Inches(4.45), Inches(10.5), Inches(0.4),
                       [{"text": "Higher Mathematics • Classes 9–10", "size": 16, "color": CYAN}])
        # start button (linked to the menu once the menu exists) is added by emit()
        self._button(s, Inches(1.25), Inches(6.15), Inches(3.5), Inches(0.55),
                     "English Version >>" if self.lang == "bn" else "বাংলা ভার্সন >>",
                     GOLD, HEADER, url=self.sibling, size=13)
        return s

    def menu_slide(self, sections):
        """Create empty menu, remembered for later fill with section links."""
        s, _ = self._new(section="menu")
        self._bg(s)
        self._header(s, "অধ্যায় সূচি" if self.lang == "bn" else "Chapter Menu")
        self.menu = s
        self._menu_sections = sections
        return s

    def fill_menu(self, section_slides):
        s = self.menu
        y = Inches(1.35)
        col_w = Inches(6.0)
        for i, (label, tgt) in enumerate(section_slides):
            col = i % 2
            row = i // 2
            x = Inches(0.6) + col * Inches(6.2)
            yy = y + row * Inches(0.62)
            self._button(s, x, yy, col_w, Inches(0.5), label, WHITE,
                         HEADER, target=tgt, size=13, border=BORDER)

    def section_header(self, title, sub=None, section=""):
        s, rec = self._new(section=section)
        self._bg(s, HEADER)
        self._rect(s, 0, Inches(3.0), SLIDE_W, Inches(1.5), ROYAL)
        self._text(s, Inches(0.9), Inches(3.05), Inches(11.5), Inches(0.8),
                   [{"text": title, "size": SIZE["h1"], "bold": True, "color": WHITE}])
        if sub:
            self._text(s, Inches(0.9), Inches(3.85), Inches(11.5), Inches(0.5),
                       [{"text": sub, "size": 16, "color": WHITE}])
        return s

    def bullets(self, title, items, kicker=None, boxed=False):
        s, rec = self._new(section=title)
        self._bg(s)
        self._header(s, title, kicker)
        if boxed:
            self._rect(s, Inches(0.5), Inches(1.35), SLIDE_W - Inches(1.0),
                       Inches(5.15), WHITE, line=BORDER, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
        parsed = []
        for it in items:
            if isinstance(it, str):
                parsed.append({"text": "•  " + it, "size": SIZE["body"], "space_after": 7})
            else:
                d = dict(it)
                if d.get("bullet", True) and not d.get("raw"):
                    d["text"] = "•  " + d["text"] if isinstance(d["text"], str) else d["text"]
                d.setdefault("size", SIZE["body"])
                d.setdefault("space_after", 7)
                parsed.append(d)
        tb = self._text(s, Inches(0.8), Inches(1.55), SLIDE_W - Inches(1.6),
                       Inches(4.9), parsed)
        animate_paragraph_sequence(s, tb, len(parsed))
        return s

    def formula_slide(self, title, rows):
        """Formulas as click-revealed lines (one formula per click)."""
        s, rec = self._new(section=title)
        self._bg(s)
        self._header(s, title, accent=GOLD)
        self._rect(s, Inches(0.5), Inches(1.25), SLIDE_W - Inches(1.0),
                   Inches(5.15), WHITE, line=BORDER,
                   shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
        self._text(s, Inches(0.8), Inches(1.32), SLIDE_W - Inches(1.6), Inches(0.3),
                   [{"text": "▼ ক্লিক করুন, সূত্রগুলো একে একে আসবে"
                             if self.lang == "bn" else
                             "▼ Click to reveal the formulas one by one",
                     "size": 11, "bold": True, "color": MUTED}])
        items = []
        for name, formula in rows:
            items.append({"text": [(name + "   ", {"bold": True, "color": MUTED,
                                                   "size": 14}),
                                   (formula, {"bold": True, "color": HEADER,
                                              "size": 16})],
                          "size": 15, "space_after": 8})
        tb = self._text(s, Inches(0.95), Inches(1.72), SLIDE_W - Inches(1.9),
                        Inches(4.5), items)
        animate_paragraph_sequence(s, tb, len(items))
        return s

    def callout(self, title, pairs, bg=RED_BG, bar=RED, kicker=None):
        s, rec = self._new(section=title)
        self._bg(s)
        self._header(s, title, kicker)
        self._rect(s, Inches(0.5), Inches(1.4), SLIDE_W - Inches(1.0),
                   Inches(5.1), bg, line=bar, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
        items = []
        for a, b in pairs:
            items.append({"text": [("%s  " % a, {"bold": True, "color": bar}),
                                   (b, {"color": TEXT})], "size": 15, "space_after": 9})
        tb = self._text(s, Inches(0.95), Inches(1.65), SLIDE_W - Inches(1.9),
                       Inches(4.7), items)
        animate_paragraph_sequence(s, tb, len(items))
        return s

    # ---- interactive question + hidden solution --------------------------
    def question(self, title, statement, given=None, ask=None,
                 buttons=None, kicker=None, source=None, parts=None):
        """A question slide; returns a handle for solution() and reveal buttons.

        ``parts`` renders exam-style sub-questions (ক/খ/গ) with their marks.
        ``source`` prints a provenance badge (board / year / year page).
        """
        s, rec = self._new(section=title)
        self._bg(s)
        self._header(s, title, kicker)
        card_h = 2.25 if len(statement) <= 210 else 2.75
        if source:
            self._text(s, Inches(0.55), Inches(1.08), SLIDE_W - Inches(1.1),
                       Inches(0.28), [{"text": "— " + source, "size": 11,
                                       "bold": True, "color": GOLD}])
            top = Inches(1.38)
        else:
            top = Inches(1.35)
        self._rect(s, Inches(0.5), top, SLIDE_W - Inches(1.0),
                   Inches(card_h), WHITE, line=BORDER,
                   shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.03)
        self._text(s, Inches(0.85), top + Inches(0.1), SLIDE_W - Inches(1.7),
                   Inches(card_h - 0.2),
                   [{"text": statement, "size": 17, "bold": False, "line_spacing": 1.08}])
        y = top + Inches(card_h) + Inches(0.12)
        extra = []
        if parts:
            for pt in parts:
                extra.append({"text": [("(%s) " % pt["key"], {"bold": True,
                                                             "color": ROYAL}),
                                       (pt["text"], {}),
                                       ("  [%s]" % pt["marks"] if pt.get("marks") else "",
                                        {"color": MUTED})],
                              "size": 14, "space_after": 4})
        if given:
            extra.append({"text": [("দেওয়া আছে: " if self.lang == "bn" else "Given: ",
                                    {"bold": True, "color": ROYAL}),
                                   (given, {})], "size": 14, "space_after": 5})
        if ask:
            extra.append({"text": [("নির্ণেয়: " if self.lang == "bn" else "To find: ",
                                    {"bold": True, "color": GREEN}),
                                   (ask, {})], "size": 14, "space_after": 5})
        if extra:
            if parts:
                lines = sum(max(1, -(-len(pt["text"]) // 95)) for pt in parts)
                extra_h = Inches(0.30) * lines + Inches(0.10)
            else:
                extra_h = Inches(6.1) - y
            self._text(s, Inches(0.9), y, SLIDE_W - Inches(1.8), extra_h, extra)
        handle = {"question": s, "buttons": buttons or [], "rec": rec}
        if parts:
            handle["buttons_y"] = min(max(Inches(5.45), y + extra_h + Inches(0.10)),
                                      Inches(6.2))
        return handle

    def solution(self, handle, variant_label, steps, answer, kind="std",
                 source=None):
        """Hidden solution slide with click-by-click line reveal."""
        s, rec = self._new(hidden=True, section="", back=handle["question"])
        self._bg(s)
        self._header(s, variant_label, accent=(GREEN if kind == "std" else
                                               (ROYAL if kind == "alt" else GOLD)))
        if source:
            self._text(s, Inches(0.55), Inches(1.08), SLIDE_W - Inches(1.1),
                       Inches(0.28), [{"text": "— " + source, "size": 10,
                                       "bold": True, "color": GOLD}])
        self._rect(s, Inches(0.5), Inches(1.2), SLIDE_W - Inches(1.0),
                   Inches(5.15), WHITE, line=BORDER, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.02)
        self._text(s, Inches(0.8), Inches(1.28), SLIDE_W - Inches(1.6), Inches(0.35),
                   [{"text": "▼ ক্লিক করুন, ধাপে ধাপে সমাধান"
                             if self.lang == "bn" else
                             "▼ Click to reveal, step by step",
                     "size": 11, "bold": True, "color": MUTED}])
        shapes = []
        y = 1.72
        avail = 6.55 - 1.72 - 0.62
        h = max(0.34, min(0.62, avail / max(1, len(steps))))
        for i, stp in enumerate(steps, start=1):
            tb = self._text(s, Inches(0.85), Inches(y), SLIDE_W - Inches(1.7), Inches(h),
                            [{"text": [("%d.  " % i, {"bold": True, "color": ROYAL}),
                                       (stp, {})], "size": SIZE["step"], "line_spacing": 1.0}])
            shapes.append(tb)
            y += h
        ans = self._rect(s, Inches(0.85), Inches(y + 0.05), SLIDE_W - Inches(1.7),
                         Inches(0.5), GREEN_BG, line=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
        atf = ans.text_frame
        atf.vertical_anchor = MSO_ANCHOR.MIDDLE
        ap = atf.paragraphs[0]
        ar = ap.add_run()
        ar.text = ("উত্তর: " if self.lang == "bn" else "Answer: ") + answer
        self._font(ar, 15, True, GREEN)
        shapes.append(ans)
        animate_click_sequence(s, shapes)
        handle.setdefault("solutions", {})[kind] = s
        return s

    def add_reveal_buttons(self, handle, specs):
        """specs = list of (label, kind, fill); one button per hidden solution.

        One to three buttons sit in a single row; four or more wrap onto a
        second row with narrower buttons so nothing runs off the slide.
        """
        if not specs:
            return
        q = handle["question"]
        y = handle.get("buttons_y", Inches(5.45))
        n = len(specs)
        gap = Inches(0.16)
        per_row = n if n <= 3 else (n + 1) // 2
        rows = 1 if n <= 3 else 2
        avail = SLIDE_W - Inches(1.0)
        total_w = min(Inches(3.7), (avail - gap * (per_row - 1)) / per_row)
        size = 13 if n <= 3 else 11
        h = Inches(0.62) if rows == 1 else Inches(0.5)
        if rows == 2:
            # lift the block so the second row clears the page number / nav bar
            y = min(y, Inches(4.95))
        for i, (label, kind, fill) in enumerate(specs):
            row, col = i // per_row, i % per_row
            in_row = min(per_row, n - row * per_row)
            row_w = total_w * in_row + gap * (in_row - 1)
            x = (SLIDE_W - row_w) / 2 + col * (total_w + gap)
            tgt = handle.get("solutions", {}).get(kind)
            self._button(q, x, y + row * (h + Inches(0.08)), total_w, h,
                         label, fill, WHITE, target=tgt, size=size)

    def mcq(self, title, question, options, answer, solution_steps, kicker=None,
            source=None):
        s, rec = self._new(section=title)
        self._bg(s)
        self._header(s, title, kicker)
        self._rect(s, Inches(0.5), Inches(1.3), SLIDE_W - Inches(1.0),
                   Inches(1.05), WHITE, line=BORDER, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
        self._text(s, Inches(0.8), Inches(1.4), SLIDE_W - Inches(1.6), Inches(0.9),
                   [{"text": question, "size": 18, "bold": True, "color": TEXT}])
        x_opts = Inches(2.55)
        if source:
            self._text(s, Inches(0.55), Inches(2.44), SLIDE_W - Inches(1.1), Inches(0.3),
                       [{"text": "— " + source, "size": 11, "bold": True, "color": GOLD}])
            x_opts = Inches(2.82)
        self._text(s, Inches(0.95), x_opts, SLIDE_W - Inches(1.9), Inches(2.3),
                   [{"text": opt, "size": 16, "space_after": 8} for opt in options])
        q = {"question": s, "solutions": {}, "rec": rec}
        self.solution(q, "উত্তর ও সমাধান" if self.lang == "bn" else "Answer & Solution",
                      solution_steps, answer, kind="std")
        self.add_reveal_buttons(q, [
            ("উত্তর ও সমাধান দেখুন" if self.lang == "bn" else "Show Answer & Solution",
             "std", ROYAL)])
        return q

    def figure(self, title, img_path, caption=None, kicker=None):
        """Full-width diagram slide with caption."""
        from PIL import Image as _Img
        from pptx.util import Emu
        s, rec = self._new(section=title)
        self._bg(s)
        self._header(s, title, kicker)
        iw, ih = _Img.open(img_path).size
        maxw, maxh = Inches(9.6), Inches(4.45)
        ratio = min(maxw / iw, maxh / ih)
        w, h = int(iw * ratio), int(ih * ratio)
        x = int((SLIDE_W - w) / 2)
        s.shapes.add_picture(img_path, Emu(x), Inches(1.45), width=Emu(w), height=Emu(h))
        if caption:
            self._text(s, Inches(0.8), Inches(6.15), SLIDE_W - Inches(1.6), Inches(0.6),
                       [{"text": caption, "size": 13, "color": MUTED}], align=PP_ALIGN.CENTER)
        return s

    def completion(self, stats):
        s, _ = self._new(section="completion")
        self._bg(s, HEADER)
        self._rect(s, 0, 0, SLIDE_W, Inches(0.16), GOLD)
        self._text(s, Inches(0.9), Inches(0.9), Inches(11.5), Inches(0.9),
                   [{"text": "অধ্যায় সম্পন্ন রিপোর্ট" if self.lang == "bn"
                             else "Chapter Completion Report",
                     "size": SIZE["h1"], "bold": True, "color": WHITE}])
        items = [{"text": "•  " + line, "size": 16, "color": SOFT, "space_after": 10}
                 for line in stats]
        self._text(s, Inches(1.0), Inches(2.3), Inches(11.0), Inches(4.0), items)
        return s

    def save(self, path):
        self.prs.save(path)
