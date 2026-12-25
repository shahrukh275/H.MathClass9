# -*- coding: utf-8 -*-
"""Chapter 9 — Exponential and Logarithmic Function (সূচকীয় ও লগারিদমীয় ফাংশন).
NCTB 2026, pp. 193-222 (BN) / 205-235 (EN)."""

CHAPTER = {
    "num": 9, "num_bn": "৯", "num_en": "9",
    "title": {"bn": "সূচকীয় ও লগারিদমীয় ফাংশন", "en": "Exponential and Logarithmic Function"},
    "pages": {"bn": "১৯৩–২২২", "en": "205–235"},
    "objectives": {
        "bn": [
            "সূচকীয় ফাংশনের ধর্ম ও লেখচিত্র বুঝতে পারবে।",
            "লগারিদমের সংজ্ঞা ও সূত্র প্রয়োগ করতে পারবে।",
            "সূচকীয় ও লগারিদমীয় সমীকরণ সমাধান করতে পারবে।",
            "লগারিদমের ভিত্তি পরিবর্তন করতে পারবে।",
        ],
        "en": [
            "Understand the properties and graph of an exponential function.",
            "Apply the definition and laws of logarithms.",
            "Solve exponential and logarithmic equations.",
            "Change the base of a logarithm.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "সূচকীয় ফাংশন", "en": "Exponential Functions"},
            "points": {
                "bn": [
                    "f(x) = aˣ (a > 0, a ≠ 1); ডোমেন R, রেঞ্জ (0, ∞)।",
                    "a > 1 হলে ক্রমবর্ধমান, 0 < a < 1 হলে হ্রাসমান।",
                    "a⁰ = 1; aˣ·aʸ = aˣ⁺ʸ; (aˣ)ʸ = aˣʸ।",
                ],
                "en": [
                    "f(x) = aˣ (a > 0, a ≠ 1); domain R, range (0, ∞).",
                    "Increasing if a > 1, decreasing if 0 < a < 1.",
                    "a⁰ = 1; aˣ·aʸ = aˣ⁺ʸ; (aˣ)ʸ = aˣʸ.",
                ],
            },
        },
        {
            "title": {"bn": "লগারিদমের সূত্র", "en": "Laws of Logarithms"},
            "points": {
                "bn": [
                    "সংজ্ঞা: logₐN = x ⟺ aˣ = N (a > 0, a ≠ 1, N > 0)।",
                    "logₐ(MN) = logₐM + logₐN; logₐ(M/N) = logₐM − logₐN।",
                    "logₐ(Mⁿ) = n logₐM; logₐa = 1; logₐ1 = 0।",
                    "ভিত্তি পরিবর্তন: logₐb = log_c b / log_c a।",
                ],
                "en": [
                    "Definition: logₐN = x ⟺ aˣ = N (a > 0, a ≠ 1, N > 0).",
                    "logₐ(MN) = logₐM + logₐN; logₐ(M/N) = logₐM − logₐN.",
                    "logₐ(Mⁿ) = n logₐM; logₐa = 1; logₐ1 = 0.",
                    "Change of base: logₐb = log_c b / log_c a.",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("সংজ্ঞা", "logₐN = x ⟺ aˣ = N"),
            ("গুণফল", "logₐ(MN) = logₐM + logₐN"),
            ("ভাগফল", "logₐ(M/N) = logₐM − logₐN"),
            ("ঘাত", "logₐ(Mⁿ) = n·logₐM"),
            ("আত্মিক", "logₐa = 1, logₐ1 = 0"),
            ("ভিত্তি পরিবর্তন", "logₐb = log_c b / log_c a"),
            ("সূচক-লগ", "a^{logₐN} = N"),
        ],
        "en": [
            ("Definition", "logₐN = x ⟺ aˣ = N"),
            ("Product", "logₐ(MN) = logₐM + logₐN"),
            ("Quotient", "logₐ(M/N) = logₐM − logₐN"),
            ("Power", "logₐ(Mⁿ) = n·logₐM"),
            ("Identities", "logₐa = 1, logₐ1 = 0"),
            ("Change of base", "logₐb = log_c b / log_c a"),
            ("Inverse", "a^{logₐN} = N"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "সমাধান কর: 2ˣ = 8।", "en": "Solve: 2ˣ = 8."},
            "std": {"bn": {"steps": ["8 = 2³।", "2ˣ = 2³ ⟹ x = 3।", "যাচাই: 2³ = 8 ✓।"], "answer": "x = 3"}, "en": {"steps": ["8 = 2³.", "2ˣ = 2³ ⟹ x = 3.", "Check: 2³ = 8 ✓."], "answer": "x = 3"}},
            "fast": {"bn": {"steps": ["উভয় পক্ষকে একই ভিত্তিতে লেখো: 2ˣ = 2³ ⟹ x=3।"], "answer": "x = 3"}, "en": {"steps": ["Write both sides with the same base: 2ˣ = 2³ ⟹ x=3."], "answer": "x = 3"}},
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "সমাধান কর: log₂x + log₂(x − 3) = 2।", "en": "Solve: log₂x + log₂(x − 3) = 2."},
            "std": {
                "bn": {"steps": ["log₂[x(x − 3)] = 2।", "x(x − 3) = 2² = 4।", "x² − 3x − 4 = 0 ⟹ (x − 4)(x + 1) = 0।", "x = 4 বা x = −1; x = −1 গ্রহণযোগ্য নয় (লগের ডোমেন)।", "∴ x = 4।"], "answer": "x = 4"},
                "en": {"steps": ["log₂[x(x − 3)] = 2.", "x(x − 3) = 2² = 4.", "x² − 3x − 4 = 0 ⟹ (x − 4)(x + 1) = 0.", "x = 4 or x = −1; x = −1 is rejected (log domain).", "∴ x = 4."], "answer": "x = 4"},
            },
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ৯.১ — প্রশ্ন ১", "en": "Exercise 9.1 — Q1"},
            "statement": {"bn": "মান নির্ণয় কর: log₂32।", "en": "Evaluate: log₂32."},
            "std": {"bn": {"steps": ["32 = 2⁵।", "log₂32 = 5।"], "answer": "5"}, "en": {"steps": ["32 = 2⁵.", "log₂32 = 5."], "answer": "5"}},
        },
        {
            "title": {"bn": "অনুশীলনী ৯.২ — প্রশ্ন ৩", "en": "Exercise 9.2 — Q3"},
            "statement": {"bn": "সমাধান কর: 3^{2x−1} = 27।", "en": "Solve: 3^{2x−1} = 27."},
            "std": {"bn": {"steps": ["27 = 3³।", "2x − 1 = 3 ⟹ 2x = 4 ⟹ x = 2।"], "answer": "x = 2"}, "en": {"steps": ["27 = 3³.", "2x − 1 = 3 ⟹ 2x = 4 ⟹ x = 2."], "answer": "x = 2"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "logₐa = কত?", "en": "logₐa = ?"}, "options": {"bn": ["ক) 0", "খ) 1", "গ) a", "ঘ) a²"], "en": ["A) 0", "B) 1", "C) a", "D) a²"]}, "answer": {"bn": "খ) 1", "en": "B) 1"}, "solve": {"bn": ["a¹ = a ⟹ logₐa = 1।"], "en": ["a¹ = a ⟹ logₐa = 1."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "log 1 (যেকোনো ভিত্তিতে) = কত?", "en": "log 1 (any base) = ?"}, "options": {"bn": ["ক) 1", "খ) 0", "গ) −1", "ঘ) অনির্ধারিত"], "en": ["A) 1", "B) 0", "C) −1", "D) undefined"]}, "answer": {"bn": "খ) 0", "en": "B) 0"}, "solve": {"bn": ["a⁰ = 1 ⟹ logₐ1 = 0।"], "en": ["a⁰ = 1 ⟹ logₐ1 = 0."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "log₂8 = কত?", "en": "log₂8 = ?"}, "options": {"bn": ["ক) 2", "খ) 3", "গ) 4", "ঘ) 8"], "en": ["A) 2", "B) 3", "C) 4", "D) 8"]}, "answer": {"bn": "খ) 3", "en": "B) 3"}, "solve": {"bn": ["8 = 2³ ⟹ log₂8 = 3।"], "en": ["8 = 2³ ⟹ log₂8 = 3."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "(ক) log₂16 নির্ণয় কর। (খ) সমাধান কর: 2^{x+1} = 32। (গ) log₃(x) + log₃(x − 2) = 1 সমাধান কর।", "en": "(a) Evaluate log₂16. (b) Solve 2^{x+1} = 32. (c) Solve log₃(x) + log₃(x − 2) = 1."},
            "std": {
                "bn": {"steps": ["(ক) 16 = 2⁴ ⟹ log₂16 = 4।", "(খ) 32 = 2⁵ ⟹ x+1 = 5 ⟹ x = 4।", "(গ) log₃[x(x−2)] = 1 ⟹ x² − 2x = 3 ⟹ x² − 2x − 3 = 0 ⟹ (x−3)(x+1)=0 ⟹ x = 3 (x=−1 বাদ)।"], "answer": "4; x=4; x=3"},
                "en": {"steps": ["(a) 16 = 2⁴ ⟹ log₂16 = 4.", "(b) 32 = 2⁵ ⟹ x+1 = 5 ⟹ x = 4.", "(c) log₃[x(x−2)] = 1 ⟹ x² − 2x = 3 ⟹ x² − 2x − 3 = 0 ⟹ (x−3)(x+1)=0 ⟹ x = 3 (x=−1 rejected)."], "answer": "4; x=4; x=3"},
            },
        },
    ],
    "alerts": {
        "bn": [("ডোমেনে:", "লগের ভেতরের রাশি ও ভিত্তি অবশ্যই ধনাত্মক; বাদ পড়া মূল বর্জন করো।"), ("সূত্রে:", "log(M+N) ≠ logM + logN; যোগ সূত্র শুধু গুণফলের জন্য।"), ("ভিত্তিতে:", "সব লগ একই ভিত্তিতে না হলে আগে ভিত্তি মিলাও।")],
        "en": [("Domain:", "Log arguments and bases must be positive; reject invalid roots."), ("Laws:", "log(M+N) ≠ logM + logN; the product law is for M·N only."), ("Base:", "If bases differ, convert to one base first.")],
    },
    "revision": {"bn": ["aˣ ধর্ম ও লেখচিত্র।", "logₐN = x ⟺ aˣ=N।", "গুণফল/ভাগফল/ঘাতের সূত্র ও ভিত্তি পরিবর্তন।", "সমাধানে ডোমেন যাচাই করো।"], "en": ["Properties and graph of aˣ.", "logₐN = x ⟺ aˣ=N.", "Product/quotient/power laws and change of base.", "Check the domain when solving."]},
    "stats": {"bn": ["মূল ধারণা: ২ স্লাইড।", "সূত্র: ৭টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 2 slides.", "Formulas: 7.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
