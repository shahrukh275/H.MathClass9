"""Fetch SSC Higher Mathematics board questions from the public RKP question bank.

The bank publishes one page per board/year with the printed board, year and
textbook page for every item, so provenance is taken from the page itself
rather than guessed.  Nothing here verifies the mathematics - that happens in
content/board.py and content/board_cq.py, by hand, before an item is used.

Run:  python fetch_board.py            (writes ../verified_board_questions/raw.json)
"""

import html
import json
import os
import re
import ssl
import urllib.request

BASE = "https://rkpitcenter.com/question-bank/ssc"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "verified_board_questions", "raw.json")

BOARDS = {
    "dhaka": "ঢাকা বোর্ড",
    "chattogram": "চট্টগ্রাম বোর্ড",
    "rajshahi": "রাজশাহী বোর্ড",
    "dinajpur": "দিনাজপুর বোর্ড",
    "cumilla": "কুমিল্লা বোর্ড",
    "sylhet": "সিলেট বোর্ড",
    "jashore": "যশোর বোর্ড",
    "barishal": "বরিশাল বোর্ড",
    "mymensingh": "ময়মনসিংহ বোর্ড",
}
YEARS = ["2022", "2023", "2024", "2025"]

CARDS = re.compile(r'<article class="rkp-mcq-card(.*?)</article>', re.S)
CARD = CARDS
NUM = re.compile(r'<span class="rkp-mcq-number">(.*?)</span>', re.S)
TITLE = re.compile(r"<h3>(.*?)</h3>", re.S)
META = re.compile(r'<div class="rkp-mcq-question-meta">(.*?)</div>', re.S)
META_SPAN = re.compile(r"<span>(.*?)</span>", re.S)
OPT = re.compile(
    r'<button type="button" class="rkp-mcq-option".*?'
    r'<span class="rkp-mcq-option-key">(.*?)</span>'
    r'<span class="rkp-mcq-option-text">(.*?)</span>'
    r"(.*?)</button>", re.S)
CORRECT_ATTR = re.compile(r'data-correct="(.*?)"')


def _txt(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def fetch(url):
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (educational use)"})
    with urllib.request.urlopen(req, timeout=45, context=ctx) as r:
        return r.read().decode("utf-8", "ignore")


def parse_mcq(page, board, year):
    out = []
    for card in CARD.findall(page):
        title = TITLE.search(card)
        if not title:
            continue
        opts = []
        correct = CORRECT_ATTR.search(card)
        for key, text, tail in OPT.findall(card):
            opts.append({"key": _txt(key), "text": _txt(text),
                         "correct": "সঠিক উত্তর" in tail})
        out.append({
            "board": board,
            "year": year,
            "number": _txt(NUM.search(card).group(1)) if NUM.search(card) else "",
            "question": _txt(title.group(1)),
            "meta": [_txt(s) for s in META_SPAN.findall(
                META.search(card).group(1))] if META.search(card) else [],
            "options": opts,
            "correct": _txt(correct.group(1)) if correct else "",
        })
    return out


PART = re.compile(
    r'<li class="rkp-cq-part"><span class="rkp-cq-key">(.*?)</span>'
    r'<span class="rkp-cq-text">(.*?)</span><span class="rkp-cq-marks">(.*?)</span>',
    re.S)
ANSWER = re.compile(
    r'<div class="rkp-mcq-written-answer rkp-cq-answer">(.*?)</div>', re.S)
YEAR_CHIP = re.compile(r"·\s*([০-৯]{4})")


def parse_cq(page, board, year):
    """CQ cards carry the stem, three sub-questions (ক/খ/গ) and full answers."""
    out = []
    for card in CARDS.findall(page):
        if 'type-cq' not in card[:120]:
            continue
        stem = TITLE.search(card)
        if not stem:
            continue
        chip = META_SPAN.findall(META.search(card).group(1)) if META.search(card) else []
        chip_txt = [_txt(c) for c in chip]
        ym = YEAR_CHIP.search(chip_txt[-1]) if chip_txt else None
        parts = [{"key": _txt(k), "text": _txt(t), "marks": _txt(m)}
                 for k, t, m in PART.findall(card)]
        answers = []
        for a in ANSWER.findall(card):
            strong = re.search(r"<strong>(.*?)</strong>", a, re.S)
            lines = [_txt(x) for x in re.split(r"<br\s*/?>", a)]
            lines = [x for x in lines if x]
            answers.append({"label": _txt(strong.group(1)) if strong else "",
                            "lines": lines})
        out.append({
            "board": board,
            "year": ym.group(1) if ym else year,
            "stem": _txt(stem.group(1)),
            "parts": parts,
            "answers": answers,
            "meta": chip_txt,
        })
    return out


def main():
    data = {"mcq": [], "cq": []}
    for slug, name in BOARDS.items():
        for y in YEARS:
            url = "%s/mcq/%s/higher-math/%s/" % (BASE, slug, y)
            try:
                page = fetch(url)
            except Exception as e:
                print("skip", url, e)
                continue
            items = parse_mcq(page, name, y)
            print("mcq", name, y, len(items))
            data["mcq"].extend(items)
        try:
            page = fetch("%s/cq/%s/higher-math/" % (BASE, slug))
        except Exception as e:
            print("skip cq", slug, e)
            continue
        items = parse_cq(page, name, "")
        print("cq", name, len(items))
        data["cq"].extend(items)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", OUT, len(data["mcq"]), "mcq", len(data["cq"]), "cq")


if __name__ == "__main__":
    main()
