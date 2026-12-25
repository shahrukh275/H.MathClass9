# -*- coding: utf-8 -*-
"""Chapter 5 — Equation (সমীকরণ). NCTB 2026, pp. 96-122 (BN) / 104-132 (EN)."""

CHAPTER = {
    "num": 5, "num_bn": "৫", "num_en": "5",
    "title": {"bn": "সমীকরণ", "en": "Equation"},
    "pages": {"bn": "৯৬–১২২", "en": "104–132"},
    "objectives": {
        "bn": [
            "দ্বিঘাত সমীকরণ বিভিন্ন পদ্ধতিতে সমাধান করতে পারবে।",
            "নিশ্চায়ক (discriminant) দিয়ে মূলের প্রকৃতি নির্ধারণ করতে পারবে।",
            "মূল ও সহগের সম্পর্ক ব্যবহার করে অজানা নির্ণয় করতে পারবে।",
            "মূল দেওয়া থাকলে সমীকরণ গঠন করতে পারবে।",
        ],
        "en": [
            "Solve quadratic equations by different methods.",
            "Determine the nature of roots using the discriminant.",
            "Use the relation between roots and coefficients.",
            "Form an equation from given roots.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "দ্বিঘাত সমীকরণ ও সমাধান", "en": "Quadratic Equations & Solutions"},
            "points": {
                "bn": [
                    "আদর্শ রূপ: ax² + bx + c = 0 (a ≠ 0)।",
                    "সমাধান পদ্ধতি: উৎপাদক, পূর্ণবর্গ, সূত্র।",
                    "সূত্র: x = (−b ± √(b² − 4ac)) / 2a।",
                    "মূলগুলো সমীকরণকে সিদ্ধ করে; প্রতিটি মান বসিয়ে যাচাই করা যায়।",
                ],
                "en": [
                    "Standard form: ax² + bx + c = 0 (a ≠ 0).",
                    "Methods: factorisation, completing the square, formula.",
                    "Formula: x = (−b ± √(b² − 4ac)) / 2a.",
                    "The roots satisfy the equation; each can be checked by substitution.",
                ],
            },
        },
        {
            "title": {"bn": "নিশ্চায়ক ও মূলের প্রকৃতি", "en": "Discriminant & Nature of Roots"},
            "points": {
                "bn": [
                    "নিশ্চায়ক D = b² − 4ac।",
                    "D > 0: দুইটি ভিন্ন বাস্তব মূল; D = 0: দুইটি সমান মূল; D < 0: বাস্তব মূল নেই।",
                    "D পূর্ণবর্গ হলে মূলদ, না হলে অমূলদ (D > 0 হলে)।",
                ],
                "en": [
                    "Discriminant D = b² − 4ac.",
                    "D > 0: two distinct real roots; D = 0: equal roots; D < 0: no real roots.",
                    "D a perfect square gives rational roots, otherwise irrational (when D > 0).",
                ],
            },
        },
        {
            "title": {"bn": "মূল ও সহগের সম্পর্ক", "en": "Roots and Coefficients"},
            "points": {
                "bn": [
                    "মূল α, β হলে α + β = −b/a এবং αβ = c/a।",
                    "সমীকরণ গঠন: x² − (α + β)x + αβ = 0।",
                    "α² + β² = (α + β)² − 2αβ; 1/α + 1/β = (α+β)/(αβ)।",
                ],
                "en": [
                    "For roots α, β: α + β = −b/a and αβ = c/a.",
                    "Equation from roots: x² − (α + β)x + αβ = 0.",
                    "α² + β² = (α + β)² − 2αβ; 1/α + 1/β = (α+β)/(αβ).",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("দ্বিঘাত সূত্র", "x = (−b ± √(b² − 4ac)) / 2a"),
            ("নিশ্চায়ক", "D = b² − 4ac"),
            ("মূলের সমষ্টি", "α + β = −b/a"),
            ("মূলের গুণফল", "αβ = c/a"),
            ("সমীকরণ গঠন", "x² − (α+β)x + αβ = 0"),
            ("সমন্বয়", "α² + β² = (α+β)² − 2αβ"),
        ],
        "en": [
            ("Quadratic formula", "x = (−b ± √(b² − 4ac)) / 2a"),
            ("Discriminant", "D = b² − 4ac"),
            ("Sum of roots", "α + β = −b/a"),
            ("Product of roots", "αβ = c/a"),
            ("Form equation", "x² − (α+β)x + αβ = 0"),
            ("Identity", "α² + β² = (α+β)² − 2αβ"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "সূত্র প্রয়োগ করে 2x² − 5x + 3 = 0 সমাধান কর।", "en": "Solve 2x² − 5x + 3 = 0 using the formula."},
            "given": {"bn": "a = 2, b = −5, c = 3", "en": "a = 2, b = −5, c = 3"},
            "std": {
                "bn": {"steps": ["D = b² − 4ac = 25 − 24 = 1।", "x = (5 ± 1)/4।", "x = 6/4 = 3/2 অথবা x = 4/4 = 1।", "যাচাই x=1: 2−5+3=0 ✓।"], "answer": "x = 3/2, 1"},
                "en": {"steps": ["D = b² − 4ac = 25 − 24 = 1.", "x = (5 ± 1)/4.", "x = 6/4 = 3/2 or x = 4/4 = 1.", "Check x=1: 2−5+3=0 ✓."], "answer": "x = 3/2, 1"},
            },
            "fast": {"bn": {"steps": ["উৎপাদক: 2x²−5x+3 = (2x−3)(x−1)।", "মূল 3/2 ও 1।"], "answer": "3/2, 1"}, "en": {"steps": ["Factor: 2x²−5x+3 = (2x−3)(x−1).", "Roots 3/2 and 1."], "answer": "3/2, 1"}},
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "x² − 5x + 6 = 0-এর মূল α, β হলে α² + β² নির্ণয় কর।", "en": "If α, β are the roots of x² − 5x + 6 = 0, find α² + β²."},
            "std": {"bn": {"steps": ["α + β = 5, αβ = 6।", "α² + β² = (α+β)² − 2αβ = 25 − 12 = 13।"], "answer": "13"}, "en": {"steps": ["α + β = 5, αβ = 6.", "α² + β² = (α+β)² − 2αβ = 25 − 12 = 13."], "answer": "13"}},
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ৫.১ — প্রশ্ন ৪", "en": "Exercise 5.1 — Q4"},
            "statement": {"bn": "x² + kx + 9 = 0-এর মূল দুইটি সমান হলে k-এর মান নির্ণয় কর।", "en": "If x² + kx + 9 = 0 has equal roots, find k."},
            "std": {"bn": {"steps": ["সমান মূল ⟹ D = 0।", "k² − 4·1·9 = 0 ⟹ k² = 36।", "k = ±6।"], "answer": "k = ±6"}, "en": {"steps": ["Equal roots ⟹ D = 0.", "k² − 4·1·9 = 0 ⟹ k² = 36.", "k = ±6."], "answer": "k = ±6"}},
        },
        {
            "title": {"bn": "অনুশীলনী ৫.২ — প্রশ্ন ২", "en": "Exercise 5.2 — Q2"},
            "statement": {"bn": "x² − 3x − 10 = 0 সমাধান কর।", "en": "Solve x² − 3x − 10 = 0."},
            "std": {"bn": {"steps": ["(x − 5)(x + 2) = 0।", "x = 5 অথবা x = −2।"], "answer": "x = 5, −2"}, "en": {"steps": ["(x − 5)(x + 2) = 0.", "x = 5 or x = −2."], "answer": "x = 5, −2"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "সমান মূলের শর্ত কোনটি?", "en": "Condition for equal roots?"}, "options": {"bn": ["ক) D > 0", "খ) D = 0", "গ) D < 0", "ঘ) D ≥ 1"], "en": ["A) D > 0", "B) D = 0", "C) D < 0", "D) D ≥ 1"]}, "answer": {"bn": "খ) D = 0", "en": "B) D = 0"}, "solve": {"bn": ["D = b²−4ac = 0 হলে মূল সমান।"], "en": ["D = b²−4ac = 0 gives equal roots."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "3x² − 6x + 2 = 0-এর মূলের সমষ্টি কত?", "en": "Sum of roots of 3x² − 6x + 2 = 0?"}, "options": {"bn": ["ক) 2", "খ) −2", "গ) 2/3", "ঘ) 3"], "en": ["A) 2", "B) −2", "C) 2/3", "D) 3"]}, "answer": {"bn": "ক) 2", "en": "A) 2"}, "solve": {"bn": ["α+β = −b/a = 6/3 = 2।"], "en": ["α+β = −b/a = 6/3 = 2."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "3x² − 6x + 2 = 0-এর মূলের গুণফল কত?", "en": "Product of roots of 3x² − 6x + 2 = 0?"}, "options": {"bn": ["ক) 2", "খ) 2/3", "গ) 3/2", "ঘ) −2/3"], "en": ["A) 2", "B) 2/3", "C) 3/2", "D) −2/3"]}, "answer": {"bn": "খ) 2/3", "en": "B) 2/3"}, "solve": {"bn": ["αβ = c/a = 2/3।"], "en": ["αβ = c/a = 2/3."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "2x² − 7x + 3 = 0। (ক) নিশ্চায়ক নির্ণয় কর। (খ) মূল দুইটি নির্ণয় কর। (গ) মূল α, β হলে α² + β² নির্ণয় কর।", "en": "2x² − 7x + 3 = 0. (a) Find the discriminant. (b) Find the roots. (c) If roots are α, β, find α² + β²."},
            "std": {
                "bn": {"steps": ["(ক) D = 49 − 24 = 25 > 0 ⟹ দুইটি ভিন্ন বাস্তব মূল।", "(খ) x = (7 ± 5)/4 ⟹ x = 3, 1/2।", "(গ) α+β = 7/2, αβ = 3/2 ⟹ α²+β² = 49/4 − 3 = 37/4।"], "answer": "D=25; x=3,1/2; α²+β²=37/4"},
                "en": {"steps": ["(a) D = 49 − 24 = 25 > 0 ⟹ two distinct real roots.", "(b) x = (7 ± 5)/4 ⟹ x = 3, 1/2.", "(c) α+β = 7/2, αβ = 3/2 ⟹ α²+β² = 49/4 − 3 = 37/4."], "answer": "D=25; x=3,1/2; α²+β²=37/4"},
            },
        },
    ],
    "alerts": {
        "bn": [
            ("সূত্রে:", "−b-তে b-এর চিহ্নসহ বসাও (b = −5 হলে −b = 5)।"),
            ("নিশ্চায়কে:", "D = b² − 4ac, এখানে 4ac পুরো গুণফল।"),
            ("মূলের প্রকৃতিতে:", "D < 0 মানে বাস্তব মূল নেই, 'শূন্য' নয়।"),
        ],
        "en": [
            ("In the formula:", "Substitute b with its sign (−b when b = −5 is 5)."),
            ("Discriminant:", "D = b² − 4ac; 4ac is one product."),
            ("Nature:", "D < 0 means no real roots, not 'zero'."),
        ],
    },
    "revision": {"bn": ["আদর্শ রূপ ax²+bx+c=0।", "সূত্র ও নিশ্চায়ক D=b²−4ac।", "মূলের সমষ্টি −b/a, গুণফল c/a।", "মূল থেকে সমীকরণ x²−(α+β)x+αβ=0।"], "en": ["Standard form ax²+bx+c=0.", "Formula and discriminant D=b²−4ac.", "Sum −b/a, product c/a.", "Equation from roots x²−(α+β)x+αβ=0."]},
    "stats": {"bn": ["মূল ধারণা: ৩ স্লাইড।", "সূত্র: ৬টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 3 slides.", "Formulas: 6.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
