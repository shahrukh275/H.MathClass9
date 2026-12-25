# -*- coding: utf-8 -*-
"""Chapter 10 — Binomial Expansion (দ্বিপদী বিস্তৃতি). NCTB 2026, pp. 223-238 (BN) / 236-251 (EN)."""

CHAPTER = {
    "num": 10, "num_bn": "১০", "num_en": "10",
    "title": {"bn": "দ্বিপদী বিস্তৃতি", "en": "Binomial Expansion"},
    "pages": {"bn": "২২৩–২৩৮", "en": "236–251"},
    "objectives": {
        "bn": [
            "দ্বিপদী উপপাদ্য ব্যবহার করে বিস্তৃতি লিখতে পারবে।",
            "সাধারণ পদ নির্ণয় করতে পারবে।",
            "নির্দিষ্ট পদ বা সহগ নির্ণয় করতে পারবে।",
            "দ্বিপদী সহগ ও প্যাসকেল ত্রিভুজ বুঝতে পারবে।",
        ],
        "en": [
            "Write expansions using the binomial theorem.",
            "Find the general term.",
            "Find a particular term or coefficient.",
            "Understand binomial coefficients and Pascal's triangle.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "দ্বিপদী উপপাদ্য", "en": "Binomial Theorem"},
            "points": {
                "bn": [
                    "(a + b)ⁿ = C(n,0)aⁿ + C(n,1)aⁿ⁻¹b + … + C(n,n)bⁿ।",
                    "সহগ C(n,r) = n!/(r!(n−r)!)।",
                    "সাধারণ পদ T_{r+1} = C(n,r) aⁿ⁻ʳ bʳ।",
                    "মোট পদ সংখ্যা = n + 1।",
                ],
                "en": [
                    "(a + b)ⁿ = C(n,0)aⁿ + C(n,1)aⁿ⁻¹b + … + C(n,n)bⁿ.",
                    "Coefficient C(n,r) = n!/(r!(n−r)!).",
                    "General term T_{r+1} = C(n,r) aⁿ⁻ʳ bʳ.",
                    "Number of terms = n + 1.",
                ],
            },
        },
        {
            "title": {"bn": "নির্দিষ্ট পদ ও সহগ", "en": "Particular Terms & Coefficients"},
            "points": {
                "bn": [
                    "মধ্য পদ: n জোড় হলে একটি (r = n/2), n বিজোড় হলে দুইটি।",
                    "x-এর নির্দিষ্ট ঘাতের সহগ পেতে সাধারণ পদে ঘাত সমান করে r বের করি।",
                    "প্যাসকেল ত্রিভুজ দিয়ে ছোট n-এর সহগ দ্রুত পাওয়া যায়।",
                    "সহগের সমষ্টি = 2ⁿ (a = b = 1 বসিয়ে)।",
                ],
                "en": [
                    "Middle term: one if n even (r = n/2), two if n odd.",
                    "For the coefficient of a given power of x, set the exponent equal to find r.",
                    "Pascal's triangle gives coefficients quickly for small n.",
                    "Sum of coefficients = 2ⁿ (put a = b = 1).",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("দ্বিপদী উপপাদ্য", "(a+b)ⁿ = Σ C(n,r) aⁿ⁻ʳ bʳ"),
            ("সহগ", "C(n,r) = n!/(r!(n−r)!)"),
            ("সাধারণ পদ", "T_{r+1} = C(n,r) aⁿ⁻ʳ bʳ"),
            ("পদসংখ্যা", "n + 1"),
            ("সহগ সমষ্টি", "2ⁿ"),
            ("C(n,0)", "C(n,0) = C(n,n) = 1"),
        ],
        "en": [
            ("Binomial theorem", "(a+b)ⁿ = Σ C(n,r) aⁿ⁻ʳ bʳ"),
            ("Coefficient", "C(n,r) = n!/(r!(n−r)!)"),
            ("General term", "T_{r+1} = C(n,r) aⁿ⁻ʳ bʳ"),
            ("Number of terms", "n + 1"),
            ("Sum of coefficients", "2ⁿ"),
            ("C(n,0)", "C(n,0) = C(n,n) = 1"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "বিস্তৃতি কর: (2x + 3)⁴।", "en": "Expand: (2x + 3)⁴."},
            "std": {
                "bn": {"steps": ["সহগ: 1, 4, 6, 4, 1।", "(2x)⁴ = 16x⁴; 4(2x)³·3 = 96x³।", "6(2x)²·3² = 216x²; 4(2x)·3³ = 216x; 3⁴ = 81।", "∴ (2x+3)⁴ = 16x⁴ + 96x³ + 216x² + 216x + 81।"], "answer": "16x⁴+96x³+216x²+216x+81"},
                "en": {"steps": ["Coefficients: 1, 4, 6, 4, 1.", "(2x)⁴ = 16x⁴; 4(2x)³·3 = 96x³.", "6(2x)²·3² = 216x²; 4(2x)·3³ = 216x; 3⁴ = 81.", "∴ (2x+3)⁴ = 16x⁴ + 96x³ + 216x² + 216x + 81."], "answer": "16x⁴+96x³+216x²+216x+81"},
            },
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "(x + 2)⁶-এর পঞ্চম পদ নির্ণয় কর।", "en": "Find the 5th term of (x + 2)⁶."},
            "std": {"bn": {"steps": ["T₅ = T_{4+1} = C(6,4) x^{6−4} 2⁴।", "= 15 · x² · 16 = 240x²।"], "answer": "240x²"}, "en": {"steps": ["T₅ = T_{4+1} = C(6,4) x^{6−4} 2⁴.", "= 15 · x² · 16 = 240x²."], "answer": "240x²"}},
            "fast": {"bn": {"steps": ["r = 5−1 = 4; C(6,4)=15; 2⁴=16 ⟹ 240x²।"], "answer": "240x²"}, "en": {"steps": ["r = 5−1 = 4; C(6,4)=15; 2⁴=16 ⟹ 240x²."], "answer": "240x²"}},
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ১০.১ — প্রশ্ন ২", "en": "Exercise 10.1 — Q2"},
            "statement": {"bn": "(x + 1/x)⁶-এর মধ্য পদ নির্ণয় কর।", "en": "Find the middle term of (x + 1/x)⁶."},
            "std": {"bn": {"steps": ["n = 6 জোড়, মধ্য পদ T_{3+1} = T₄।", "T₄ = C(6,3) x^{6−3} (1/x)³ = 20 · x³ · 1/x³ = 20।"], "answer": "20"}, "en": {"steps": ["n = 6 even, middle term T_{3+1} = T₄.", "T₄ = C(6,3) x^{6−3} (1/x)³ = 20 · x³ · 1/x³ = 20."], "answer": "20"}},
        },
        {
            "title": {"bn": "অনুশীলনী ১০.২ — প্রশ্ন ৪", "en": "Exercise 10.2 — Q4"},
            "statement": {"bn": "(2 + 3x)⁵-এর বিস্তৃতিতে x³-এর সহগ নির্ণয় কর।", "en": "Find the coefficient of x³ in (2 + 3x)⁵."},
            "std": {"bn": {"steps": ["T_{r+1} = C(5,r) 2^{5−r} (3x)^r।", "x³ ⟹ r = 3।", "সহগ = C(5,3)·2²·3³ = 10·4·27 = 1080।"], "answer": "1080"}, "en": {"steps": ["T_{r+1} = C(5,r) 2^{5−r} (3x)^r.", "x³ ⟹ r = 3.", "Coefficient = C(5,3)·2²·3³ = 10·4·27 = 1080."], "answer": "1080"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "C(n,0) = কত?", "en": "C(n,0) = ?"}, "options": {"bn": ["ক) 0", "খ) 1", "গ) n", "ঘ) n!"], "en": ["A) 0", "B) 1", "C) n", "D) n!"]}, "answer": {"bn": "খ) 1", "en": "B) 1"}, "solve": {"bn": ["C(n,0) = 1।"], "en": ["C(n,0) = 1."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "(a + b)⁵-এ মোট পদ কত?", "en": "How many terms does (a + b)⁵ have?"}, "options": {"bn": ["ক) 5", "খ) 6", "গ) 4", "ঘ) 10"], "en": ["A) 5", "B) 6", "C) 4", "D) 10"]}, "answer": {"bn": "খ) 6", "en": "B) 6"}, "solve": {"bn": ["পদসংখ্যা = n+1 = 6।"], "en": ["Number of terms = n+1 = 6."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "(1 + x)ⁿ-এর সহগের সমষ্টি কত?", "en": "Sum of coefficients of (1 + x)ⁿ?"}, "options": {"bn": ["ক) n", "খ) 2ⁿ", "গ) n²", "ঘ) 2n"], "en": ["A) n", "B) 2ⁿ", "C) n²", "D) 2n"]}, "answer": {"bn": "খ) 2ⁿ", "en": "B) 2ⁿ"}, "solve": {"bn": ["x = 1 বসালে (1+1)ⁿ = 2ⁿ।"], "en": ["Put x = 1: (1+1)ⁿ = 2ⁿ."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "(ক) (a+b)³-এর বিস্তৃতি লেখ। (খ) (1+2x)⁵-এর x²-এর সহগ নির্ণয় কর। (গ) C(6,2) নির্ণয় কর।", "en": "(a) Write the expansion of (a+b)³. (b) Find the coefficient of x² in (1+2x)⁵. (c) Evaluate C(6,2)."},
            "std": {
                "bn": {"steps": ["(ক) (a+b)³ = a³ + 3a²b + 3ab² + b³।", "(খ) T_{r+1}=C(5,r)(2x)^r; x² ⟹ r=2; সহগ = C(5,2)·2² = 10·4 = 40।", "(গ) C(6,2) = 6!/(2!·4!) = 15।"], "answer": "a³+3a²b+3ab²+b³; 40; 15"},
                "en": {"steps": ["(a) (a+b)³ = a³ + 3a²b + 3ab² + b³.", "(b) T_{r+1}=C(5,r)(2x)^r; x² ⟹ r=2; coefficient = C(5,2)·2² = 10·4 = 40.", "(c) C(6,2) = 6!/(2!·4!) = 15."], "answer": "a³+3a²b+3ab²+b³; 40; 15"},
            },
        },
    ],
    "alerts": {
        "bn": [("চিহ্নে:", "b ঋণাত্মক হলে বিজোড় ঘাতের পদে ঋণাত্মক চিহ্ন আসে।"), ("সহগে:", "সহগ বলতে শুধু C(n,r), আর 'পদের মান' বলতে পূর্ণ সহগ (a-এর ঘাতসহ)।"), ("সাধারণ পদে:", "T₅ = r=4, r=5 নয় — এক ধাপ কম।")],
        "en": [("Signs:", "If b is negative, odd-power terms get a minus sign."), ("Coefficient:", "'Coefficient' may mean C(n,r) alone or the full numeric factor — read the question."), ("General term:", "T₅ uses r = 4, not 5 — one lower.")],
    },
    "revision": {"bn": ["(a+b)ⁿ বিস্তৃতি ও C(n,r)।", "সাধারণ পদ T_{r+1}।", "মধ্য পদ ও নির্দিষ্ট সহগ নির্ণয়।", "সহগ সমষ্টি 2ⁿ।"], "en": ["(a+b)ⁿ expansion and C(n,r).", "General term T_{r+1}.", "Middle term and particular coefficient.", "Sum of coefficients 2ⁿ."]},
    "stats": {"bn": ["মূল ধারণা: ২ স্লাইড।", "সূত্র: ৬টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 2 slides.", "Formulas: 6.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
