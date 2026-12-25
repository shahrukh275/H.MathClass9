"""Content registry: imports every chapter module and exposes CHAPTERS."""

from . import ch01, ch02, ch03, ch04, ch05, ch06, ch07
from . import ch08, ch09, ch10, ch11, ch12, ch13, ch14, ch15

from .board import BOARD
from .board_cq import BOARD_CQ
from .board_cq_more import BOARD_CQ_MORE
from .board_2025 import BOARD_2025
from .alt_methods import ALT
from .activities import ACTIVITIES
from .cq_part_alts import PART_ALT
from .udvash import UDVASH
from .board_mcq_old import BOARD_MCQ_OLD
from .figures import FIGURES

CHAPTERS = [
    ch01.CHAPTER, ch02.CHAPTER, ch03.CHAPTER, ch04.CHAPTER, ch05.CHAPTER,
    ch06.CHAPTER, ch07.CHAPTER, ch08.CHAPTER, ch09.CHAPTER, ch10.CHAPTER,
    ch11.CHAPTER, ch12.CHAPTER, ch13.CHAPTER, ch14.CHAPTER, ch15.CHAPTER,
]

# Attach verified SSC board MCQs (Dhaka Board 2025, p.22) to their chapters.
for _ch in CHAPTERS:
    _ch.setdefault("mcqs", [])
    _ch["mcqs"].extend(BOARD.get(_ch["num"], []))
    _ch["mcqs"].extend(BOARD_2025.get(_ch["num"], []))
    # Verified board CQs first, then the AI-authored practice CQs.
    _ch["cqs"] = (BOARD_CQ.get(_ch["num"], [])
                  + BOARD_CQ_MORE.get(_ch["num"], [])
                  + _ch.get("cqs", []))
    _ch["figures"] = FIGURES.get(_ch["num"], [])

# Attach alternative-method solutions (keyed by chapter, kind and index).
for _ch in CHAPTERS:
    for _kind, _idx, _alt in ALT.get(_ch["num"], []):
        _ch[_kind][_idx]["alt"] = _alt

# In-text কাজ / নিজে কর tasks, rendered between the examples and the exercise.
for _ch in CHAPTERS:
    _ch["activities"] = ACTIVITIES.get(_ch["num"], [])

# Alternative methods for individual board-CQ sub-questions.
for (_num, _idx, _kind), _alt in PART_ALT.items():
    _cq = BOARD_CQ[_num][_idx]
    _hit = [p for p in _cq["part_solutions"] if p["kind"] == _kind]
    assert _hit, "no part %s in CQ %d/%d" % (_kind, _num, _idx)
    _hit[0]["alt"] = _alt

# Udvash 2026 question-bank MCQs (secondary source, board+year as printed).
for _num, _items in UDVASH.items():
    _ch = next(c for c in CHAPTERS if c["num"] == _num)
    _ch["mcqs"] = _ch["mcqs"] + _items

# Board CQs are numbered in the order they appear; renumber so a chapter with
# two verified board CQs does not show "বোর্ড সৃজনশীল" twice without a number.
for _ch in CHAPTERS:
    _n = 0
    for _cq in _ch["cqs"]:
        if "বোর্ড" in _cq.get("source", {}).get("bn", ""):
            _n += 1
            _cq["title"] = {"bn": "বোর্ড সৃজনশীল %d" % _n,
                            "en": "Board CQ %d" % _n}

# 2022-2023 board MCQs, appended after the 2025 sets so the newest papers lead.
for _num, _items in BOARD_MCQ_OLD.items():
    _ch = next(c for c in CHAPTERS if c["num"] == _num)
    for _i, _m in enumerate(_items, 1):
        _m["title"] = {"bn": "বোর্ড MCQ (২০২২-২৩) %d" % _i,
                       "en": "Board MCQ (2022-23) %d" % _i}
    _ch["mcqs"] = _ch["mcqs"] + _items
