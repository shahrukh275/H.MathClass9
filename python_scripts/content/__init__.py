"""Content registry: imports every chapter module and exposes CHAPTERS."""

from . import ch01, ch02, ch03, ch04, ch05, ch06, ch07
from . import ch08, ch09, ch10, ch11, ch12, ch13, ch14, ch15

from .board import BOARD
from .board_cq import BOARD_CQ
from .board_2025 import BOARD_2025
from .alt_methods import ALT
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
    _ch["cqs"] = BOARD_CQ.get(_ch["num"], []) + _ch.get("cqs", [])
    _ch["figures"] = FIGURES.get(_ch["num"], [])

# Attach alternative-method solutions (keyed by chapter, kind and index).
for _ch in CHAPTERS:
    for _kind, _idx, _alt in ALT.get(_ch["num"], []):
        _ch[_kind][_idx]["alt"] = _alt
