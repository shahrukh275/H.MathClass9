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

## Sources not usable in this build

- Satt Academy board/CQ pages returned a 4.7 KB JavaScript shell with no question
  content (client-side rendering / bot protection); not scraped.
- Nobodoot test-paper PDF is a school selection-test compilation, not board papers;
  not ingested and never labelled as board questions.

## Chapter structure confirmed for this build

1. Set and Function 2. Algebraic Expression 3. Geometry 4. Geometric Constructions
5. Equation 6. Inequality 7. Infinite Series 8. Trigonometry
9. Exponential and Logarithmic Function 10. Binomial Expansion
11. Coordinate Geometry 12. Planar Vector 13. Solid Geometry 14. Probability
15. Some Memorable Mathematicians.
