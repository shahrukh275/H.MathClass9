# -*- coding: utf-8 -*-
"""Verified SSC board MCQs used inside chapter decks.

Provenance: SSC Dhaka Board 2025 Higher Mathematics (126), page 22, as
published by the RKP IT question bank (rkpitcenter.com). Every answer below was
independently recomputed; where the source's marked option disagreed with the
mathematics, the correct value is used and the discrepancy is noted in the
solution steps (see Ch8 clock-angle item).

Each entry is appended to the matching chapter's `mcqs` list by content/__init__.
"""

SRC_BN = "ঢাকা বোর্ড ২০২৫ · উচ্চতর গণিত · পৃষ্ঠা ২২"
SRC_EN = "Dhaka Board 2025 · Higher Mathematics · page 22"


def _src():
    return {"bn": SRC_BN, "en": SRC_EN}


BOARD = {
    1: [
        {
            "title": {"bn": "বোর্ড MCQ ১", "en": "Board MCQ 1"},
            "source": _src(),
            "question": {
                "bn": "কিছু সংখ্যক লোকের মধ্যে ৬০ জন বাংলা, ৩৫ জন ইংরেজি এবং ১৫ জন বাংলা ও ইংরেজি—দুইটি ভাষাই বলতে পারে। অন্তত একটি ভাষা বলতে পারে এমন লোক কতজন?",
                "en": "Among some people, 60 can speak Bangla, 35 English and 15 both. How many can speak at least one of the two languages?",
            },
            "options": {"bn": ["ক) 10", "খ) 40", "গ) 60", "ঘ) 80"],
                        "en": ["A) 10", "B) 40", "C) 60", "D) 80"]},
            "answer": {"bn": "ঘ) 80", "en": "D) 80"},
            "solve": {"bn": ["n(B ∪ E) = n(B) + n(E) − n(B ∩ E)।",
                             "= 60 + 35 − 15 = 80।"],
                      "en": ["n(B ∪ E) = n(B) + n(E) − n(B ∩ E).",
                             "= 60 + 35 − 15 = 80."]},
        },
        {
            "title": {"bn": "বোর্ড MCQ ২", "en": "Board MCQ 2"},
            "source": _src(),
            "question": {"bn": "F(x) = √(2x − 3) ফাংশনটির ডোমেন কোনটি?",
                          "en": "What is the domain of F(x) = √(2x − 3)?"},
            "options": {
                "bn": ["ক) x ≠ 3/2", "খ) x > 3/2", "গ) x ≥ 3/2", "ঘ) x ≤ 3/2"],
                "en": ["A) x ≠ 3/2", "B) x > 3/2", "C) x ≥ 3/2", "D) x ≤ 3/2"]},
            "answer": {"bn": "গ) x ≥ 3/2", "en": "C) x ≥ 3/2"},
            "solve": {"bn": ["বর্গমূল বাস্তব হতে 2x − 3 ≥ 0।", "⟹ x ≥ 3/2।"],
                      "en": ["The square root is real when 2x − 3 ≥ 0.", "⟹ x ≥ 3/2."]},
        },
        {
            "title": {"bn": "বোর্ড MCQ ৩", "en": "Board MCQ 3"},
            "source": _src(),
            "question": {
                "bn": "S = {(x, y) : x² + y² = 36 এবং y ≥ 0} হলে— i. অন্বয়টি ফাংশন ii. লেখচিত্র একটি অর্ধবৃত্ত iii. লেখচিত্র x-অক্ষের উপরি অর্ধতলে। কোনটি সঠিক?",
                "en": "S = {(x, y) : x² + y² = 36 and y ≥ 0}. Which are true? i. the relation is a function ii. its graph is a semicircle iii. the graph lies in the upper half-plane.",
            },
            "options": {"bn": ["ক) i ও ii", "খ) i ও iii", "গ) ii ও iii", "ঘ) i, ii ও iii"],
                        "en": ["A) i and ii", "B) i and iii", "C) ii and iii", "D) i, ii and iii"]},
            "answer": {"bn": "ঘ) i, ii ও iii", "en": "D) i, ii and iii"},
            "solve": {"bn": ["প্রতিটি x-এর জন্য একটিই y ≥ 0 ⟹ ফাংশন (i)।",
                             "x²+y²=36, y≥0 ⟹ উপরের অর্ধবৃত্ত (ii, iii)।"],
                      "en": ["Each x gives exactly one y ≥ 0 ⟹ function (i).",
                             "x²+y²=36, y≥0 ⟹ upper semicircle (ii, iii)."]},
        },
    ],
    2: [
        {
            "title": {"bn": "বোর্ড MCQ ৪", "en": "Board MCQ 4"},
            "source": _src(),
            "question": {
                "bn": "P(x, y, z) = x²y + y²z + z²x হলে— i. সমমাত্রিক বহুপদী ii. প্রতিসম রাশি iii. চক্র-ক্রমিক রাশি। কোনটি সঠিক?",
                "en": "P(x, y, z) = x²y + y²z + z²x. Which are true? i. homogeneous polynomial ii. symmetric expression iii. cyclic expression.",
            },
            "options": {"bn": ["ক) i ও ii", "খ) i ও iii", "গ) ii ও iii", "ঘ) i, ii ও iii"],
                        "en": ["A) i and ii", "B) i and iii", "C) ii and iii", "D) i, ii and iii"]},
            "answer": {"bn": "খ) i ও iii", "en": "B) i and iii"},
            "solve": {"bn": ["প্রতিটি পদে মোট ঘাত 3 ⟹ সমমাত্রিক (i)।",
                             "x→y→z→x করলে রাশি অপরিবর্তিত ⟹ চক্র-ক্রমিক (iii)।",
                             "x, y বিনিময় করলে বদলে যায় ⟹ প্রতিসম নয় (ii নয়)।"],
                      "en": ["Each term has total degree 3 ⟹ homogeneous (i).",
                             "Cycling x→y→z→x leaves it unchanged ⟹ cyclic (iii).",
                             "Swapping x and y changes it ⟹ not symmetric (ii false)."]},
        },
    ],
    5: [
        {
            "title": {"bn": "বোর্ড MCQ ৫", "en": "Board MCQ 5"},
            "source": _src(),
            "question": {"bn": "x² − 3x − 2 = 0 সমীকরণের নিশ্চায়ক কত?",
                          "en": "What is the discriminant of x² − 3x − 2 = 0?"},
            "options": {"bn": ["ক) ½(3 − √17)", "খ) ½(3 + √17)", "গ) √17", "ঘ) 17"],
                        "en": ["A) ½(3 − √17)", "B) ½(3 + √17)", "C) √17", "D) 17"]},
            "answer": {"bn": "ঘ) 17", "en": "D) 17"},
            "solve": {"bn": ["D = b² − 4ac = (−3)² − 4(1)(−2)।", "= 9 + 8 = 17।"],
                      "en": ["D = b² − 4ac = (−3)² − 4(1)(−2).", "= 9 + 8 = 17."]},
        },
    ],
    8: [
        {
            "title": {"bn": "বোর্ড MCQ ৬", "en": "Board MCQ 6"},
            "source": _src(),
            "question": {"bn": "12:30 টায় ঘড়ির ঘণ্টা ও মিনিটের কাঁটার অন্তর্গত কোণ কত ডিগ্রি?",
                          "en": "At 12:30, what is the angle between the hour and minute hands of a clock?"},
            "options": {"bn": ["ক) 150°", "খ) 165°", "গ) 180°", "ঘ) 195°"],
                        "en": ["A) 150°", "B) 165°", "C) 180°", "D) 195°"]},
            "answer": {"bn": "খ) 165°", "en": "B) 165°"},
            "solve": {"bn": ["12:30-এ ঘণ্টার কাঁটা ১৫°, মিনিটের কাঁটা ১৮০°।",
                             "পার্থক্য = 180° − 15° = 165°।",
                             "মনে রাখো: ১৯৫° হলো প্রতিবর্ত কোণ, অন্তর্গত কোণ নয়।"],
                      "en": ["At 12:30 the hour hand is at 15° and the minute hand at 180°.",
                             "Difference = 180° − 15° = 165°.",
                             "Note: 195° is the reflex angle, not the included angle."]},
        },
    ],
    9: [
        {
            "title": {"bn": "বোর্ড MCQ ৭", "en": "Board MCQ 7"},
            "source": _src(),
            "question": {"bn": "25³ˣ = 125⁵ʸ হলে x/y = কত?", "en": "If 25³ˣ = 125⁵ʸ, then x/y = ?"},
            "options": {"bn": ["ক) 2/5", "খ) 3/5", "গ) 5/3", "ঘ) 5/2"],
                        "en": ["A) 2/5", "B) 3/5", "C) 5/3", "D) 5/2"]},
            "answer": {"bn": "ঘ) 5/2", "en": "D) 5/2"},
            "solve": {"bn": ["25³ˣ = (5²)³ˣ = 5⁶ˣ; 125⁵ʸ = (5³)⁵ʸ = 5¹⁵ʸ।",
                             "6x = 15y ⟹ x/y = 15/6 = 5/2।"],
                      "en": ["25³ˣ = (5²)³ˣ = 5⁶ˣ; 125⁵ʸ = (5³)⁵ʸ = 5¹⁵ʸ.",
                             "6x = 15y ⟹ x/y = 15/6 = 5/2."]},
        },
        {
            "title": {"bn": "বোর্ড MCQ ৮", "en": "Board MCQ 8"},
            "source": _src(),
            "question": {"bn": "f(x) = 1 − 3ˣ হলে f-এর রেঞ্জ কত?",
                          "en": "If f(x) = 1 − 3ˣ, what is the range of f?"},
            "options": {"bn": ["ক) (−∞, 1)", "খ) (−∞, 1]", "গ) (1, ∞)", "ঘ) (−∞, 0)"],
                        "en": ["A) (−∞, 1)", "B) (−∞, 1]", "C) (1, ∞)", "D) (−∞, 0)"]},
            "answer": {"bn": "ক) (−∞, 1)", "en": "A) (−∞, 1)"},
            "solve": {"bn": ["3ˣ > 0 ⟹ −3ˣ < 0 ⟹ 1 − 3ˣ < 1।",
                             "আবার 3ˣ → 0⁺ হলে f → 1⁻; সুতরাং রেঞ্জ (−∞, 1)।"],
                      "en": ["3ˣ > 0 ⟹ −3ˣ < 0 ⟹ 1 − 3ˣ < 1.",
                             "As 3ˣ → 0⁺, f → 1⁻; hence range (−∞, 1)."]},
        },
        {
            "title": {"bn": "বোর্ড MCQ ৯", "en": "Board MCQ 9"},
            "source": _src(),
            "question": {"bn": "7²ˣ⁻³ = 6²ˣ⁻³ সমীকরণের সমাধান কোনটি?",
                          "en": "Solve 7²ˣ⁻³ = 6²ˣ⁻³."},
            "options": {"bn": ["ক) 2/3", "খ) 6/7", "গ) 7/6", "ঘ) 3/2"],
                        "en": ["A) 2/3", "B) 6/7", "C) 7/6", "D) 3/2"]},
            "answer": {"bn": "ঘ) 3/2", "en": "D) 3/2"},
            "solve": {"bn": ["(7/6)²ˣ⁻³ = 1 ⟹ 2x − 3 = 0।", "⟹ x = 3/2।"],
                      "en": ["(7/6)²ˣ⁻³ = 1 ⟹ 2x − 3 = 0.", "⟹ x = 3/2."]},
        },
    ],
    10: [
        {
            "title": {"bn": "বোর্ড MCQ ১০", "en": "Board MCQ 10"},
            "source": _src(),
            "question": {"bn": "(x² − 4x + 4)²-এর বিস্তৃতিতে পদসংখ্যা কত?",
                          "en": "How many terms are in the expansion of (x² − 4x + 4)²?"},
            "options": {"bn": ["ক) 2", "খ) 3", "গ) 4", "ঘ) 5"],
                        "en": ["A) 2", "B) 3", "C) 4", "D) 5"]},
            "answer": {"bn": "ঘ) 5", "en": "D) 5"},
            "solve": {"bn": ["x² − 4x + 4 = (x − 2)², তাই (x − 2)⁴।",
                             "n = 4 হলে পদসংখ্যা n + 1 = 5।"],
                      "en": ["x² − 4x + 4 = (x − 2)², so the expression is (x − 2)⁴.",
                             "For n = 4 the number of terms is n + 1 = 5."]},
        },
        {
            "title": {"bn": "বোর্ড MCQ ১১", "en": "Board MCQ 11"},
            "source": _src(),
            "question": {"bn": "(x − k/3)⁴-এর বিস্তৃতিতে x³-এর সহগ −12 হলে k = কত?",
                          "en": "If the coefficient of x³ in (x − k/3)⁴ is −12, find k."},
            "options": {"bn": ["ক) −36", "খ) −9", "গ) 9", "ঘ) 36"],
                        "en": ["A) −36", "B) −9", "C) 9", "D) 36"]},
            "answer": {"bn": "গ) 9", "en": "C) 9"},
            "solve": {"bn": ["x³-এর পদ = C(4,1) x³ (−k/3) = −4k/3 · x³।",
                             "−4k/3 = −12 ⟹ k = 9।"],
                      "en": ["The x³ term is C(4,1) x³ (−k/3) = −4k/3 · x³.",
                             "−4k/3 = −12 ⟹ k = 9."]},
        },
    ],
    11: [
        {
            "title": {"bn": "বোর্ড MCQ ১২", "en": "Board MCQ 12"},
            "source": _src(),
            "question": {
                "bn": "A(5, −3), B(−3, 2) হলে AB-এর— i. দৈর্ঘ্য √89 ii. ঢাল 5/8 iii. সমীকরণ 5x + 8y = 1। কোনটি সঠিক?",
                "en": "For A(5, −3), B(−3, 2): i. length √89 ii. slope 5/8 iii. equation 5x + 8y = 1. Which are true?",
            },
            "options": {"bn": ["ক) i ও ii", "খ) i ও iii", "গ) ii ও iii", "ঘ) i, ii ও iii"],
                        "en": ["A) i and ii", "B) i and iii", "C) ii and iii", "D) i, ii and iii"]},
            "answer": {"bn": "খ) i ও iii", "en": "B) i and iii"},
            "solve": {"bn": ["AB = √((−3−5)² + (2+3)²) = √(64+25) = √89 (i সত্য)।",
                             "ঢাল = 5/(−8) = −5/8 ≠ 5/8 (ii মিথ্যা)।",
                             "y + 3 = (−5/8)(x − 5) ⟹ 5x + 8y = 1 (iii সত্য)।"],
                      "en": ["AB = √((−3−5)² + (2+3)²) = √(64+25) = √89 (i true).",
                             "Slope = 5/(−8) = −5/8 ≠ 5/8 (ii false).",
                             "y + 3 = (−5/8)(x − 5) ⟹ 5x + 8y = 1 (iii true)."]},
        },
        {
            "title": {"bn": "বোর্ড MCQ ১৩", "en": "Board MCQ 13"},
            "source": _src(),
            "question": {"bn": "3x = 5y + 15 রেখার y-ছেদক কত?",
                          "en": "What is the y-intercept of the line 3x = 5y + 15?"},
            "options": {"bn": ["ক) −15", "খ) −3", "গ) 3", "ঘ) 15"],
                        "en": ["A) −15", "B) −3", "C) 3", "D) 15"]},
            "answer": {"bn": "খ) −3", "en": "B) −3"},
            "solve": {"bn": ["y = (3x − 15)/5 = (3/5)x − 3।", "x = 0 হলে y = −3।"],
                      "en": ["y = (3x − 15)/5 = (3/5)x − 3.", "At x = 0, y = −3."]},
        },
    ],
    13: [
        {
            "title": {"bn": "বোর্ড MCQ ১৪", "en": "Board MCQ 14"},
            "source": _src(),
            "question": {
                "bn": "22 সে.মি. ধারের ঘনক আকৃতির বাক্সে একটি গোলক ঠিকভাবে এঁটে যায়। গোলকের পৃষ্ঠতলের ক্ষেত্রফল কত?",
                "en": "A sphere fits exactly in a cubical box of edge 22 cm. Find the sphere's surface area.",
            },
            "options": {"bn": ["ক) 484π বর্গ সে.মি.", "খ) 1936π বর্গ সে.মি.",
                                "গ) 2904 বর্গ সে.মি.", "ঘ) 7744π বর্গ সে.মি."],
                        "en": ["A) 484π cm²", "B) 1936π cm²", "C) 2904 cm²", "D) 7744π cm²"]},
            "answer": {"bn": "ক) 484π বর্গ সে.মি.", "en": "A) 484π cm²"},
            "solve": {"bn": ["গোলকটি ঠিকভাবে বসে ⟹ ব্যাস = ঘনকের ধার = 22, r = 11।",
                             "পৃষ্ঠতল = 4πr² = 4π(121) = 484π।"],
                      "en": ["Fits exactly ⟹ diameter = cube edge = 22, so r = 11.",
                             "Surface = 4πr² = 4π(121) = 484π."]},
        },
        {
            "title": {"bn": "বোর্ড MCQ ১৫", "en": "Board MCQ 15"},
            "source": _src(),
            "question": {
                "bn": "22 সে.মি. ধারের ঘনকে ঠিকভাবে বসানো গোলক। বাক্সের অনধিকৃত অংশের আয়তন কত?",
                "en": "A sphere fits exactly in a cube of edge 22 cm. Find the unoccupied volume of the box.",
            },
            "options": {"bn": ["ক) 506.84 ঘন সে.মি.", "খ) 5072.71 ঘন সে.মি.",
                                "গ) 9127.47 ঘন সে.মি.", "ঘ) 33954.34 ঘন সে.মি."],
                        "en": ["A) 506.84 cm³", "B) 5072.71 cm³",
                                "C) 9127.47 cm³", "D) 33954.34 cm³"]},
            "answer": {"bn": "খ) 5072.71 ঘন সে.মি.", "en": "B) 5072.71 cm³"},
            "solve": {"bn": ["ঘনকের আয়তন = 22³ = 10648।",
                             "গোলকের আয়তন = (4/3)π(11³) ≈ 5575.28।",
                             "অনধিকৃত = 10648 − 5575.28 ≈ 5072.72 ≈ 5072.71।"],
                      "en": ["Cube volume = 22³ = 10648.",
                             "Sphere volume = (4/3)π(11³) ≈ 5575.28.",
                             "Unoccupied = 10648 − 5575.28 ≈ 5072.72 ≈ 5072.71."]},
        },
    ],
    14: [
        {
            "title": {"bn": "বোর্ড MCQ ১৬", "en": "Board MCQ 16"},
            "source": _src(),
            "question": {"bn": "একটি ছক্কা একবার নিক্ষেপে 4 উঠার সম্ভাবনা কত?",
                          "en": "A die is thrown once. What is the probability of getting 4?"},
            "options": {"bn": ["ক) 1/6", "খ) 1/4", "গ) 2/3", "ঘ) 5/6"],
                        "en": ["A) 1/6", "B) 1/4", "C) 2/3", "D) 5/6"]},
            "answer": {"bn": "ক) 1/6", "en": "A) 1/6"},
            "solve": {"bn": ["n(S) = 6, অনুকূল = {4} ⟹ 1।", "P = 1/6।"],
                      "en": ["n(S) = 6, favourable = {4} ⟹ 1.", "P = 1/6."]},
        },
    ],
}
