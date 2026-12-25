# Source References

## Official textbook

- Publisher: National Curriculum and Textbook Board (NCTB), Bangladesh.
- Edition used: **2026 academic year** (copyright page dated October 2025).
- Bangla version: 342 pages; English version: 354 pages.
- Both PDFs are **scanned images without a text layer**, so no automated text
  extraction was possible. Chapter structure was confirmed from the rendered
  table-of-contents pages; content is authored to the NCTB syllabus.

## Verified question source

- RKP IT Training Center SSC Higher Mathematics MCQ bank:
  `https://rkpitcenter.com/question-bank/ssc/mcq/dhaka/higher-math/`
- Ingested: SSC **Dhaka Board 2025**, Higher Mathematics (126), page 22.
- 20 questions were embedded in the page; **16 were selected**, independently
  re-solved and added to their chapters (`content/board.py`).
  4 were excluded: 2 depended on a printed figure that the page does not show,
  and 2 had stems truncated by the source markup.
- Data file: `verified_board_questions/dhaka_2025_mcq.json`.

## Satt Academy — current accessibility (checked this build)

- The board-exam index is reachable in a real browser and, with the subject
  filter, lists SSC Higher Mathematics for 9 boards: 2026 (MCQ 25 each) and
  2025 (MCQ 25 + CQ 32 each).
- The 2026 Dhaka MCQ page is server-rendered with MathML stems and marks the
  correct option with a check icon. It was inspected but **not ingested**:
  several items depend on printed figures and the flattened MathML loses
  fraction/grouping structure, so pasting it would risk wrong answers.
- 2025 exam slugs return HTTP 404 outside the browser session, so the 2025 CQ
  papers could not be downloaded.
- Nobodoot test-paper PDF is a school selection-test compilation, not board
  papers; not ingested and never labelled as board questions.

## Chapter structure confirmed for this build

1. Set and Function 2. Algebraic Expression 3. Geometry 4. Geometric Constructions
5. Equation 6. Inequality 7. Infinite Series 8. Trigonometry
9. Exponential and Logarithmic Function 10. Binomial Expansion
11. Coordinate Geometry 12. Planar Vector 13. Solid Geometry 14. Probability
15. Some Memorable Mathematicians.
