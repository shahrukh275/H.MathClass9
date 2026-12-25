# Source References

## Official textbook

- Publisher: National Curriculum and Textbook Board (NCTB), Bangladesh.
- Edition used: **2026 academic year** (copyright page dated October 2025).
- Bangla version: 342 pages; English version: 354 pages.
- Both PDFs are **scanned images without a text layer**, so no automated text
  extraction was possible. Chapter structure was confirmed from the rendered
  table-of-contents pages; concept text is authored to the NCTB syllabus.

## Board question sources actually ingested

- RKP IT Training Center SSC Higher Mathematics question bank,
  `https://rkpitcenter.com/question-bank/ssc/{mcq,cq}/<board>/higher-math/`.
  Every card prints the board, the year and the source page, which is what
  makes an independent provenance claim possible.
- Retrieved by `python_scripts/fetch_board.py`; the untouched scrape is
  `verified_board_questions/raw.json` (720 MCQs and 72 CQs across 9 boards,
  2022–2025).
- Ingested and re-solved: **109 MCQs** and **22 CQs** (62 sub-questions).
  Items depending on a printed figure, or whose options are images, were left
  out rather than guessed.

## UDVASH material — inspected, not usable for this syllabus

- `https://udvash.com/media/Files/PDF/Math.pdf` downloaded (4.1 MB, 12 pages).
  The file is **HSC Higher Mathematics** (complex numbers, De Moivre, roots of
  polynomials) — not the SSC Class 9–10 syllabus — so none of it was ingested.
  Its ToUnicode map is also broken, which garbles extracted text.
- The 2026 Udvash SSC share is a third-party Google Drive link. It was downloaded, its contents checked against the stated title and edition, and used as a secondary source - see the Udvash section below.

## Sources reviewed but not usable

- Satt Academy: index reachable in a browser, but the exam slugs return HTTP 404
  outside a browser session and the 2026 pages are MathML-flattened.
- Nobodoot test-paper PDF: a school selection-test compilation, not board papers.

## Chapter structure confirmed for this build

1. Set and Function 2. Algebraic Expression 3. Geometry 4. Geometric Constructions
5. Equation 6. Inequality 7. Infinite Series 8. Trigonometry
9. Exponential and Logarithmic Function 10. Binomial Expansion
11. Coordinate Geometry 12. Planar Vector 13. Solid Geometry 14. Probability
15. Some Memorable Mathematicians.

## Udvash question bank (secondary source, ingested)

`SSC 2026 উচ্চতর গণিত প্রশ্নব্যাংক`, Udvash Academic & Admission Care,
September 2025 edition, 268 scanned pages, obtained from the Google Drive
link published on udvashfreenotes.blogspot.com. File metadata and the
sha256 checksum are in `verified_board_questions/udvash_2026.json`.

The scan has no text layer, so pages were read as rendered images. The
book prints a board abbreviation and year next to each board question
(`[দি.বো. '২১]`), plus its own MCQ answer key and short explanations.
**Board and year are therefore as printed by Udvash, not verified against
the original paper**, and the slides say so in the source badge. Every
answer was recomputed independently; one printed key
(দি.বো. '২৫, tan20x = cot10x) is contradicted by its own worked
explanation and by the mathematics, so the correct option is used.

Currently ingested: 19 board MCQs from pdf pages 48 (chapter 7) and 88
(chapter 8), covering board years 2019-2025. The remaining chapters of the
bank - and the CQ section, whose printed tags reach back to ২০১৫ - are not
ingested yet.
