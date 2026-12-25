# PowerPoint QA Report

Structural validation across every generated deck (`python_scripts/qa_validate.py`).

- Decks checked: **32**
- Decks valid: **32**
- Total slides: **1902**
- Hidden solution slides: **750**
- Animation timelines (`p:timing`): **948**
- Animated visible slides (concepts, formulas, alerts): **198**
- Slides offering a solution button: **265**
- Solution hyperlinks: **5492**

Assertions per deck, in addition to XML well-formedness and hyperlink resolution:

- every shape lies inside the 13.333″ × 7.5″ slide;
- every hidden slide carries a working **Hide Solution** button;
- every hidden slide is linked from at least one visible slide (nothing orphaned);
- every visible slide that shows a solution button links to a hidden solution;
- every `hlinkClick` relationship id resolves in the slide's `.rels`.

| Deck | Slides | Hidden | Timelines | Question slides | OK |
|---|---|---|---|---|---|
| bangla_edition/HigherMath_Ch01_Bangla.pptx | 81 | 35 | 43 | 0 | yes |
| bangla_edition/HigherMath_Ch02_Bangla.pptx | 64 | 27 | 33 | 0 | yes |
| bangla_edition/HigherMath_Ch03_Bangla.pptx | 62 | 23 | 30 | 0 | yes |
| bangla_edition/HigherMath_Ch04_Bangla.pptx | 56 | 19 | 25 | 0 | yes |
| bangla_edition/HigherMath_Ch05_Bangla.pptx | 64 | 26 | 33 | 0 | yes |
| bangla_edition/HigherMath_Ch06_Bangla.pptx | 56 | 20 | 27 | 0 | yes |
| bangla_edition/HigherMath_Ch07_Bangla.pptx | 85 | 37 | 44 | 0 | yes |
| bangla_edition/HigherMath_Ch08_Bangla.pptx | 79 | 32 | 39 | 0 | yes |
| bangla_edition/HigherMath_Ch09_Bangla.pptx | 66 | 27 | 33 | 0 | yes |
| bangla_edition/HigherMath_Ch10_Bangla.pptx | 64 | 26 | 32 | 0 | yes |
| bangla_edition/HigherMath_Ch11_Bangla.pptx | 68 | 29 | 36 | 0 | yes |
| bangla_edition/HigherMath_Ch12_Bangla.pptx | 59 | 23 | 29 | 0 | yes |
| bangla_edition/HigherMath_Ch13_Bangla.pptx | 61 | 23 | 29 | 0 | yes |
| bangla_edition/HigherMath_Ch14_Bangla.pptx | 63 | 25 | 32 | 0 | yes |
| bangla_edition/HigherMath_Ch15_Bangla.pptx | 22 | 3 | 9 | 0 | yes |
| bangla_edition/HigherMath_Master_Bangla.pptx | 1 | 0 | 0 | 0 | yes |
| english_edition/HigherMath_Ch01_English.pptx | 81 | 35 | 43 | 23 | yes |
| english_edition/HigherMath_Ch02_English.pptx | 64 | 27 | 33 | 17 | yes |
| english_edition/HigherMath_Ch03_English.pptx | 62 | 23 | 30 | 16 | yes |
| english_edition/HigherMath_Ch04_English.pptx | 56 | 19 | 25 | 16 | yes |
| english_edition/HigherMath_Ch05_English.pptx | 64 | 26 | 33 | 17 | yes |
| english_edition/HigherMath_Ch06_English.pptx | 56 | 20 | 27 | 15 | yes |
| english_edition/HigherMath_Ch07_English.pptx | 85 | 37 | 44 | 27 | yes |
| english_edition/HigherMath_Ch08_English.pptx | 79 | 32 | 39 | 25 | yes |
| english_edition/HigherMath_Ch09_English.pptx | 66 | 27 | 33 | 19 | yes |
| english_edition/HigherMath_Ch10_English.pptx | 64 | 26 | 32 | 18 | yes |
| english_edition/HigherMath_Ch11_English.pptx | 68 | 29 | 36 | 18 | yes |
| english_edition/HigherMath_Ch12_English.pptx | 59 | 23 | 29 | 16 | yes |
| english_edition/HigherMath_Ch13_English.pptx | 61 | 23 | 29 | 18 | yes |
| english_edition/HigherMath_Ch14_English.pptx | 63 | 25 | 32 | 17 | yes |
| english_edition/HigherMath_Ch15_English.pptx | 22 | 3 | 9 | 3 | yes |
| english_edition/HigherMath_Master_English.pptx | 1 | 0 | 0 | 0 | yes |
