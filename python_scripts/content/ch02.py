# -*- coding: utf-8 -*-
"""Chapter 2 — Algebraic Expression (বীজগাণিতিক রাশি). NCTB 2026, pp. 38-62 (BN) / 41-67 (EN)."""

CHAPTER = {
    "num": 2, "num_bn": "২", "num_en": "2",
    "title": {"bn": "বীজগাণিতিক রাশি", "en": "Algebraic Expression"},
    "pages": {"bn": "৩৮–৬২", "en": "41–67"},
    "objectives": {
        "bn": [
            "বহুপদী রাশি, তার মাত্রা ও সহগ চিনতে পারবে।",
            "ভাগশেষ উপপাদ্য ও উৎপাদক উপপাদ্য প্রয়োগ করতে পারবে।",
            "উৎপাদক উপপাদ্যের সাহায্যে বহুপদী উৎপাদকে বিশ্লেষণ করতে পারবে।",
            "বীজগাণিতিক অভেদ ব্যবহার করে রাশির মান নির্ণয় করতে পারবে।",
        ],
        "en": [
            "Recognise polynomials, their degree and coefficients.",
            "Apply the remainder theorem and the factor theorem.",
            "Factorise polynomials using the factor theorem.",
            "Evaluate expressions using algebraic identities.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "বহুপদী ও ভাগশেষ উপপাদ্য", "en": "Polynomials & Remainder Theorem"},
            "points": {
                "bn": [
                    "বহুপদী: p(x) = a₀xⁿ + a₁xⁿ⁻¹ + … + aₙ (a₀ ≠ 0), সর্বোচ্চ ঘাত n = মাত্রা।",
                    "ভাগশেষ উপপাদ্য: p(x)-কে (x − a) দিয়ে ভাগ করলে ভাগশেষ = p(a)।",
                    "উৎপাদক উপপাদ্য: p(a) = 0 হলে (x − a) হলো p(x)-এর একটি উৎপাদক।",
                    "ভাগশেষ শূন্য মানে ভাজক উৎপাদক; শূন্য নয় মানে উৎপাদক নয়।",
                ],
                "en": [
                    "Polynomial: p(x) = a₀xⁿ + a₁xⁿ⁻¹ + … + aₙ (a₀ ≠ 0); n = degree.",
                    "Remainder theorem: the remainder when p(x) is divided by (x − a) is p(a).",
                    "Factor theorem: if p(a) = 0, then (x − a) is a factor of p(x).",
                    "Zero remainder means the divisor is a factor; non-zero means it is not.",
                ],
            },
        },
        {
            "title": {"bn": "অভেদ ও উৎপাদক বিশ্লেষণ", "en": "Identities & Factorisation"},
            "points": {
                "bn": [
                    "a² − b² = (a + b)(a − b); a³ ± b³ = (a ± b)(a² ∓ ab + b²)।",
                    "(a + b)³ = a³ + 3a²b + 3ab² + b³।",
                    "a³ + b³ + c³ − 3abc = (a+b+c)(a²+b²+c² − ab − bc − ca)।",
                    "কিউবিক উৎপাদকে: একটি শিকড় অনুমান করে (x − a) বের করি, তারপর বাকি দ্বিঘাত উৎপাদক করি।",
                ],
                "en": [
                    "a² − b² = (a + b)(a − b); a³ ± b³ = (a ± b)(a² ∓ ab + b²).",
                    "(a + b)³ = a³ + 3a²b + 3ab² + b³.",
                    "a³ + b³ + c³ − 3abc = (a+b+c)(a²+b²+c² − ab − bc − ca).",
                    "For a cubic: guess one root to get (x − a), then factorise the remaining quadratic.",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("বর্গের অভেদ", "(a ± b)² = a² ± 2ab + b²"),
            ("বর্গের অন্তর", "a² − b² = (a + b)(a − b)"),
            ("ঘনফলের যোগ/অন্তর", "a³ ± b³ = (a ± b)(a² ∓ ab + b²)"),
            ("ঘনের বিস্তৃতি", "(a + b)³ = a³ + 3a²b + 3ab² + b³"),
            ("তিন চলক", "a³+b³+c³−3abc = (a+b+c)(a²+b²+c²−ab−bc−ca)"),
            ("ভাগশেষ উপপাদ্য", "ভাগশেষ = p(a), ভাজক (x − a)"),
            ("উৎপাদক উপপাদ্য", "p(a) = 0 ⟹ (x − a) উৎপাদক"),
        ],
        "en": [
            ("Square", "(a ± b)² = a² ± 2ab + b²"),
            ("Difference of squares", "a² − b² = (a + b)(a − b)"),
            ("Sum/difference of cubes", "a³ ± b³ = (a ± b)(a² ∓ ab + b²)"),
            ("Cube expansion", "(a + b)³ = a³ + 3a²b + 3ab² + b³"),
            ("Three variables", "a³+b³+c³−3abc = (a+b+c)(a²+b²+c²−ab−bc−ca)"),
            ("Remainder theorem", "remainder = p(a) for divisor (x − a)"),
            ("Factor theorem", "p(a) = 0 ⟹ (x − a) is a factor"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {
                "bn": "ভাগশেষ উপপাদ্য ব্যবহার করে p(x) = x³ − 4x² + 5x − 2-কে (x − 2) দিয়ে ভাগ করলে ভাগশেষ নির্ণয় কর এবং (x − 2) উৎপাদক কি না বল।",
                "en": "Using the remainder theorem, find the remainder when p(x) = x³ − 4x² + 5x − 2 is divided by (x − 2), and state whether (x − 2) is a factor.",
            },
            "given": {"bn": "p(x) = x³ − 4x² + 5x − 2, ভাজক (x − 2)", "en": "p(x) = x³ − 4x² + 5x − 2, divisor (x − 2)"},
            "ask": {"bn": "ভাগশেষ ও উৎপাদক যাচাই", "en": "Remainder and factor check"},
            "std": {
                "bn": {
                    "steps": [
                        "(x − 2) = (x − a) রূপে a = 2।",
                        "ভাগশেষ = p(2) = 2³ − 4·2² + 5·2 − 2।",
                        "= 8 − 16 + 10 − 2 = 0।",
                        "ভাগশেষ 0, তাই (x − 2) হলো p(x)-এর একটি উৎপাদক।",
                    ],
                    "answer": "ভাগশেষ 0; (x − 2) উৎপাদক",
                },
                "en": {
                    "steps": [
                        "(x − 2) = (x − a) gives a = 2.",
                        "Remainder = p(2) = 2³ − 4·2² + 5·2 − 2.",
                        "= 8 − 16 + 10 − 2 = 0.",
                        "The remainder is 0, so (x − 2) is a factor of p(x).",
                    ],
                    "answer": "Remainder 0; (x − 2) is a factor",
                },
            },
            "fast": {
                "bn": {"steps": ["সহগ 1, −4, 5, −2 নিয়ে a = 2 বসাই (সংক্ষিপ্ত ভাগ)।", "1 → 2 → −2 → 2 → 1 → 0, ভাগশেষ 0।"], "answer": "0"},
                "en": {"steps": ["Synthetic division with coefficients 1, −4, 5, −2 and a = 2.", "1 → 2 → −2 → 2 → 1 → 0, remainder 0."], "answer": "0"},
            },
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {
                "bn": "উৎপাদক উপপাদ্য ব্যবহার করে x³ − 6x² + 11x − 6 উৎপাদকে বিশ্লেষণ কর।",
                "en": "Factorise x³ − 6x² + 11x − 6 using the factor theorem.",
            },
            "given": {"bn": "p(x) = x³ − 6x² + 11x − 6", "en": "p(x) = x³ − 6x² + 11x − 6"},
            "ask": {"bn": "পূর্ণ উৎপাদক", "en": "Complete factorisation"},
            "std": {
                "bn": {
                    "steps": [
                        "p(1) = 1 − 6 + 11 − 6 = 0, তাই (x − 1) উৎপাদক।",
                        "ভাগ করে পাই x³ − 6x² + 11x − 6 = (x − 1)(x² − 5x + 6)।",
                        "x² − 5x + 6 = (x − 2)(x − 3)।",
                        "সুতরাং p(x) = (x − 1)(x − 2)(x − 3)।",
                    ],
                    "answer": "(x − 1)(x − 2)(x − 3)",
                },
                "en": {
                    "steps": [
                        "p(1) = 1 − 6 + 11 − 6 = 0, so (x − 1) is a factor.",
                        "Dividing gives x³ − 6x² + 11x − 6 = (x − 1)(x² − 5x + 6).",
                        "x² − 5x + 6 = (x − 2)(x − 3).",
                        "Thus p(x) = (x − 1)(x − 2)(x − 3).",
                    ],
                    "answer": "(x − 1)(x − 2)(x − 3)",
                },
            },
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ২.১ — প্রশ্ন ৩", "en": "Exercise 2.1 — Q3"},
            "statement": {
                "bn": "x³ − 3x² + kx − 6 বহুপদীটি (x − 2) দ্বারা বিভাজ্য হলে k-এর মান নির্ণয় কর।",
                "en": "If x³ − 3x² + kx − 6 is divisible by (x − 2), find k.",
            },
            "std": {
                "bn": {
                    "steps": ["বিভাজ্য ⟹ p(2) = 0।", "p(2) = 8 − 12 + 2k − 6 = 2k − 10।", "2k − 10 = 0 ⟹ k = 5।"],
                    "answer": "k = 5",
                },
                "en": {
                    "steps": ["Divisible ⟹ p(2) = 0.", "p(2) = 8 − 12 + 2k − 6 = 2k − 10.", "2k − 10 = 0 ⟹ k = 5."],
                    "answer": "k = 5",
                },
            },
        },
        {
            "title": {"bn": "অনুশীলনী ২.২ — প্রশ্ন ২", "en": "Exercise 2.2 — Q2"},
            "statement": {
                "bn": "x³ + 6x² + 11x + 6 উৎপাদকে বিশ্লেষণ কর।",
                "en": "Factorise x³ + 6x² + 11x + 6.",
            },
            "std": {
                "bn": {
                    "steps": [
                        "p(−1) = −1 + 6 − 11 + 6 = 0, তাই (x + 1) উৎপাদক।",
                        "ভাগফল x² + 5x + 6 = (x + 2)(x + 3)।",
                        "∴ p(x) = (x + 1)(x + 2)(x + 3)।",
                    ],
                    "answer": "(x + 1)(x + 2)(x + 3)",
                },
                "en": {
                    "steps": [
                        "p(−1) = −1 + 6 − 11 + 6 = 0, so (x + 1) is a factor.",
                        "Quotient x² + 5x + 6 = (x + 2)(x + 3).",
                        "∴ p(x) = (x + 1)(x + 2)(x + 3).",
                    ],
                    "answer": "(x + 1)(x + 2)(x + 3)",
                },
            },
        },
    ],
    "mcqs": [
        {
            "title": {"bn": "MCQ ১", "en": "MCQ 1"},
            "question": {"bn": "3x⁴ − 2x² + 1 বহুপদীর মাত্রা কত?", "en": "What is the degree of 3x⁴ − 2x² + 1?"},
            "options": {"bn": ["ক) 2", "খ) 3", "গ) 4", "ঘ) 1"], "en": ["A) 2", "B) 3", "C) 4", "D) 1"]},
            "answer": {"bn": "গ) 4", "en": "C) 4"},
            "solve": {"bn": ["সর্বোচ্চ ঘাত 4, তাই মাত্রা 4।"], "en": ["Highest power is 4, so degree = 4."]},
        },
        {
            "title": {"bn": "MCQ ২", "en": "MCQ 2"},
            "question": {"bn": "x² + 3x + 2-কে (x + 1) দিয়ে ভাগ করলে ভাগশেষ কত?", "en": "Remainder of x² + 3x + 2 divided by (x + 1)?"},
            "options": {"bn": ["ক) 0", "খ) 2", "গ) 3", "ঘ) 1"], "en": ["A) 0", "B) 2", "C) 3", "D) 1"]},
            "answer": {"bn": "ক) 0", "en": "A) 0"},
            "solve": {"bn": ["p(−1) = 1 − 3 + 2 = 0।"], "en": ["p(−1) = 1 − 3 + 2 = 0."]},
        },
        {
            "title": {"bn": "MCQ ৩", "en": "MCQ 3"},
            "question": {"bn": "(a + b)² − (a − b)² = কত?", "en": "(a + b)² − (a − b)² = ?"},
            "options": {"bn": ["ক) 2ab", "খ) 4ab", "গ) a²+b²", "ঘ) 0"], "en": ["A) 2ab", "B) 4ab", "C) a²+b²", "D) 0"]},
            "answer": {"bn": "খ) 4ab", "en": "B) 4ab"},
            "solve": {"bn": ["(a²+2ab+b²) − (a²−2ab+b²) = 4ab।"], "en": ["(a²+2ab+b²) − (a²−2ab+b²) = 4ab."]},
        },
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {
                "bn": "p(x) = x³ − 2x² − 5x + 6। (ক) p(1) নির্ণয় কর। (খ) p(x) উৎপাদকে বিশ্লেষণ কর। (গ) p(3)-এর মান যাচাই কর।",
                "en": "p(x) = x³ − 2x² − 5x + 6. (a) Find p(1). (b) Factorise p(x). (c) Verify p(3).",
            },
            "std": {
                "bn": {
                    "steps": [
                        "(ক) p(1) = 1 − 2 − 5 + 6 = 0, তাই (x − 1) উৎপাদক।",
                        "(খ) ভাগফল x² − x − 6 = (x − 3)(x + 2); ∴ p(x) = (x − 1)(x − 3)(x + 2)।",
                        "(গ) p(3) = 27 − 18 − 15 + 6 = 0; উৎপাদক রূপ থেকেও (3−1)(3−3)(3+2)=0 ✓।",
                    ],
                    "answer": "p(x) = (x−1)(x−3)(x+2), p(3)=0",
                },
                "en": {
                    "steps": [
                        "(a) p(1) = 1 − 2 − 5 + 6 = 0, so (x − 1) is a factor.",
                        "(b) Quotient x² − x − 6 = (x − 3)(x + 2); ∴ p(x) = (x − 1)(x − 3)(x + 2).",
                        "(c) p(3) = 27 − 18 − 15 + 6 = 0; also (3−1)(3−3)(3+2) = 0 ✓.",
                    ],
                    "answer": "p(x) = (x−1)(x−3)(x+2), p(3)=0",
                },
            },
        },
    ],
    "alerts": {
        "bn": [
            ("চিহ্নে:", "p(−a) বসানোর সময় ঋণাত্মক চিহ্ন ও ঘাতের জোড়/বিজোড় যত্নে দেখো।"),
            ("উৎপাদক উপপাদ্যে:", "শুধু একটি শিকড় পেলে কিউবিক শেষ হয় না; বাকি দ্বিঘাতও উৎপাদক করো।"),
            ("অভেদে:", "a³ − b³-এর দ্বিতীয় বন্ধনীতে চিহ্ন উল্টে যায় (a² + ab + b²)।"),
        ],
        "en": [
            ("Signs:", "When substituting p(−a), handle negative signs and odd/even powers carefully."),
            ("Factor theorem:", "One root does not finish a cubic; factorise the remaining quadratic too."),
            ("Identities:", "In a³ − b³ the second bracket flips signs (a² + ab + b²)."),
        ],
    },
    "revision": {
        "bn": [
            "বহুপদীর মাত্রা = সর্বোচ্চ ঘাত; ভাগশেষ = p(a)।",
            "p(a)=0 ⟺ (x−a) উৎপাদক।",
            "কিউবিক: একটি শিকড় → রৈখিক উৎপাদক → দ্বিঘাত উৎপাদক।",
            "a³±b³ ও (a+b)³ অভেদ মুখস্থ রাখো।",
        ],
        "en": [
            "Degree = highest power; remainder = p(a).",
            "p(a)=0 ⟺ (x−a) is a factor.",
            "Cubic: one root → linear factor → factorise the quadratic.",
            "Memorise a³±b³ and (a+b)³ identities.",
        ],
    },
    "stats": {
        "bn": ["মূল ধারণা: ২ স্লাইড।", "সূত্র: ৭টি।", "উদাহরণ: ২টি (প্রচলিত + দ্রুত)।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।", "সব সমাধান লাইন-বাই-লাইন অ্যানিমেটেড।"],
        "en": ["Core concepts: 2 slides.", "Formulas: 7.", "Examples: 2 (standard + fast).", "Exercises: 2.", "MCQs: 3.", "CQ: 1.", "All solutions animated line by line."],
    },
}
