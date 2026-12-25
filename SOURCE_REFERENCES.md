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
- Ingested and re-solved: **71 MCQs** and **14 CQs** (38 sub-questions).
  Items depending on a printed figure, or whose options are images, were left
  out rather than guessed.

## UDVASH material — inspected, not usable for this syllabus

- `https://udvash.com/media/Files/PDF/Math.pdf` downloaded (4.1 MB, 12 pages).
  The file is **HSC Higher Mathematics** (complex numbers, De Moivre, roots of
  polynomials) — not the SSC Class 9–10 syllabus — so none of it was ingested.
  Its ToUnicode map is also broken, which garbles extracted text.
- The 2026 Udvash SSC link is a third-party Google Drive share; not used.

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
