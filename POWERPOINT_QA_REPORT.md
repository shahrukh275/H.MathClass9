# PowerPoint QA Report

Structural validation across every generated deck (`python_scripts/qa_validate.py`).

- Decks checked: **32**
- Decks valid: **32**
- Total slides: **1552**
- Hidden solution slides: **554**
- Animation timelines (`p:timing`): **752**
- Animated visible slides (concepts, formulas, alerts): **198**
- Slides offering a solution button: **204**
- Solution hyperlinks: **4650**

Assertions per deck, in addition to XML well-formedness and hyperlink resolution:

- every shape lies inside the 13.333″ × 7.5″ slide;
- every hidden slide carries a working **Hide Solution** button;
- every hidden slide is linked from at least one visible slide (nothing orphaned);
- every visible slide that shows a solution button links to a hidden solution;
- every `hlinkClick` relationship id resolves in the slide's `.rels`.

| Deck | Slides | Hidden | Timelines | Question slides | OK |
|---|---|---|---|---|---|
| bangla_edition/HigherMath_Ch01_Bangla.pptx | 71 | 29 | 37 | 0 | yes |
| bangla_edition/HigherMath_Ch02_Bangla.pptx | 54 | 21 | 27 | 0 | yes |
| bangla_edition/HigherMath_Ch03_Bangla.pptx | 53 | 18 | 25 | 0 | yes |
| bangla_edition/HigherMath_Ch04_Bangla.pptx | 48 | 15 | 21 | 0 | yes |
| bangla_edition/HigherMath_Ch05_Bangla.pptx | 53 | 19 | 26 | 0 | yes |
| bangla_edition/HigherMath_Ch06_Bangla.pptx | 47 | 15 | 22 | 0 | yes |
| bangla_edition/HigherMath_Ch07_Bangla.pptx | 53 | 20 | 27 | 0 | yes |
| bangla_edition/HigherMath_Ch08_Bangla.pptx | 54 | 19 | 26 | 0 | yes |
| bangla_edition/HigherMath_Ch09_Bangla.pptx | 56 | 21 | 27 | 0 | yes |
| bangla_edition/HigherMath_Ch10_Bangla.pptx | 55 | 21 | 27 | 0 | yes |
| bangla_edition/HigherMath_Ch11_Bangla.pptx | 56 | 21 | 28 | 0 | yes |
| bangla_edition/HigherMath_Ch12_Bangla.pptx | 49 | 17 | 23 | 0 | yes |
| bangla_edition/HigherMath_Ch13_Bangla.pptx | 52 | 18 | 24 | 0 | yes |
| bangla_edition/HigherMath_Ch14_Bangla.pptx | 54 | 20 | 27 | 0 | yes |
| bangla_edition/HigherMath_Ch15_Bangla.pptx | 20 | 3 | 9 | 0 | yes |
| bangla_edition/HigherMath_Master_Bangla.pptx | 1 | 0 | 0 | 0 | yes |
| english_edition/HigherMath_Ch01_English.pptx | 71 | 29 | 37 | 20 | yes |
| english_edition/HigherMath_Ch02_English.pptx | 54 | 21 | 27 | 14 | yes |
| english_edition/HigherMath_Ch03_English.pptx | 53 | 18 | 25 | 13 | yes |
| english_edition/HigherMath_Ch04_English.pptx | 48 | 15 | 21 | 13 | yes |
| english_edition/HigherMath_Ch05_English.pptx | 53 | 19 | 26 | 14 | yes |
| english_edition/HigherMath_Ch06_English.pptx | 47 | 15 | 22 | 12 | yes |
| english_edition/HigherMath_Ch07_English.pptx | 53 | 20 | 27 | 13 | yes |
| english_edition/HigherMath_Ch08_English.pptx | 54 | 19 | 26 | 14 | yes |
| english_edition/HigherMath_Ch09_English.pptx | 56 | 21 | 27 | 16 | yes |
| english_edition/HigherMath_Ch10_English.pptx | 55 | 21 | 27 | 15 | yes |
| english_edition/HigherMath_Ch11_English.pptx | 56 | 21 | 28 | 15 | yes |
| english_edition/HigherMath_Ch12_English.pptx | 49 | 17 | 23 | 13 | yes |
| english_edition/HigherMath_Ch13_English.pptx | 52 | 18 | 24 | 15 | yes |
| english_edition/HigherMath_Ch14_English.pptx | 54 | 20 | 27 | 14 | yes |
| english_edition/HigherMath_Ch15_English.pptx | 20 | 3 | 9 | 3 | yes |
| english_edition/HigherMath_Master_English.pptx | 1 | 0 | 0 | 0 | yes |
