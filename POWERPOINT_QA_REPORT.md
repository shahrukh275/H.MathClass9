# PowerPoint QA Report

Structural validation across every generated deck (`python_scripts/qa_validate.py`).

- Decks checked: **32**
- Decks valid: **32**
- Total slides: **1150**
- Hidden solution slides: **292**
- Animation timelines (`p:timing`): **292**

Each deck was reloaded with python-pptx, every XML part parsed with lxml, and
every `hlinkClick` relationship id resolved against its `.rels` file.

| Deck | Slides | Hidden | Timelines | OK |
|---|---|---|---|---|
| bangla_edition/HigherMath_Ch01_Bangla.pptx | 55 | 19 | 19 | yes |
| bangla_edition/HigherMath_Ch02_Bangla.pptx | 38 | 10 | 10 | yes |
| bangla_edition/HigherMath_Ch03_Bangla.pptx | 39 | 9 | 9 | yes |
| bangla_edition/HigherMath_Ch04_Bangla.pptx | 36 | 8 | 8 | yes |
| bangla_edition/HigherMath_Ch05_Bangla.pptx | 39 | 10 | 10 | yes |
| bangla_edition/HigherMath_Ch06_Bangla.pptx | 36 | 8 | 8 | yes |
| bangla_edition/HigherMath_Ch07_Bangla.pptx | 37 | 9 | 9 | yes |
| bangla_edition/HigherMath_Ch08_Bangla.pptx | 39 | 9 | 9 | yes |
| bangla_edition/HigherMath_Ch09_Bangla.pptx | 42 | 12 | 12 | yes |
| bangla_edition/HigherMath_Ch10_Bangla.pptx | 40 | 11 | 11 | yes |
| bangla_edition/HigherMath_Ch11_Bangla.pptx | 40 | 10 | 10 | yes |
| bangla_edition/HigherMath_Ch12_Bangla.pptx | 35 | 8 | 8 | yes |
| bangla_edition/HigherMath_Ch13_Bangla.pptx | 39 | 10 | 10 | yes |
| bangla_edition/HigherMath_Ch14_Bangla.pptx | 39 | 10 | 10 | yes |
| bangla_edition/HigherMath_Ch15_Bangla.pptx | 20 | 3 | 3 | yes |
| bangla_edition/HigherMath_Master_Bangla.pptx | 1 | 0 | 0 | yes |
| english_edition/HigherMath_Ch01_English.pptx | 55 | 19 | 19 | yes |
| english_edition/HigherMath_Ch02_English.pptx | 38 | 10 | 10 | yes |
| english_edition/HigherMath_Ch03_English.pptx | 39 | 9 | 9 | yes |
| english_edition/HigherMath_Ch04_English.pptx | 36 | 8 | 8 | yes |
| english_edition/HigherMath_Ch05_English.pptx | 39 | 10 | 10 | yes |
| english_edition/HigherMath_Ch06_English.pptx | 36 | 8 | 8 | yes |
| english_edition/HigherMath_Ch07_English.pptx | 37 | 9 | 9 | yes |
| english_edition/HigherMath_Ch08_English.pptx | 39 | 9 | 9 | yes |
| english_edition/HigherMath_Ch09_English.pptx | 42 | 12 | 12 | yes |
| english_edition/HigherMath_Ch10_English.pptx | 40 | 11 | 11 | yes |
| english_edition/HigherMath_Ch11_English.pptx | 40 | 10 | 10 | yes |
| english_edition/HigherMath_Ch12_English.pptx | 35 | 8 | 8 | yes |
| english_edition/HigherMath_Ch13_English.pptx | 39 | 10 | 10 | yes |
| english_edition/HigherMath_Ch14_English.pptx | 39 | 10 | 10 | yes |
| english_edition/HigherMath_Ch15_English.pptx | 20 | 3 | 3 | yes |
| english_edition/HigherMath_Master_English.pptx | 1 | 0 | 0 | yes |
