"""Content registry: imports every chapter module and exposes CHAPTERS."""

from . import ch01, ch02, ch03, ch04, ch05, ch06, ch07
from . import ch08, ch09, ch10, ch11, ch12, ch13, ch14, ch15

from .board import BOARD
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
    _ch["figures"] = FIGURES.get(_ch["num"], [])
