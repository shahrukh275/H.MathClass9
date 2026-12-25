# -*- coding: utf-8 -*-
"""Chapter 6 — Inequality (অসমতা). NCTB 2026, pp. 123-135 (BN) / 133-146 (EN)."""

CHAPTER = {
    "num": 6, "num_bn": "৬", "num_en": "6",
    "title": {"bn": "অসমতা", "en": "Inequality"},
    "pages": {"bn": "১২৩–১৩৫", "en": "133–146"},
    "objectives": {
        "bn": [
            "রৈখিক অসমতার সমাধান সেট সংখ্যারেখায় দেখাতে পারবে।",
            "দ্বিঘাত অসমতা চিহ্ন-বিশ্লেষণে সমাধান করতে পারবে।",
            "পরমমান (modulus) অসমতা সমাধান করতে পারবে।",
            "অসমতার ধর্ম ও চিহ্ন-পরিবর্তনের নিয়ম প্রয়োগ করতে পারবে।",
        ],
        "en": [
            "Show solution sets of linear inequalities on a number line.",
            "Solve quadratic inequalities by sign analysis.",
            "Solve modulus inequalities.",
            "Apply the properties of inequalities and sign rules.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "রৈখিক অসমতা ও ধর্ম", "en": "Linear Inequalities & Properties"},
            "points": {
                "bn": [
                    "উভয় পক্ষে একই সংখ্যা যোগ/বিয়োগ করলে অসমতার দিক অপরিবর্তিত থাকে।",
                    "ধনাত্মক সংখ্যা দিয়ে গুণ/ভাগ করলে দিক অপরিবর্তিত থাকে।",
                    "ঋণাত্মক সংখ্যা দিয়ে গুণ/ভাগ করলে অসমতার চিহ্ন উল্টে যায়।",
                    "সমাধান সেট সংখ্যারেখায় ফাঁকা/ভরা বিন্দু দিয়ে দেখানো হয়।",
                ],
                "en": [
                    "Adding/subtracting the same number keeps the inequality direction.",
                    "Multiplying/dividing by a positive number keeps the direction.",
                    "Multiplying/dividing by a negative number flips the inequality sign.",
                    "Solution sets are shown on a number line with open/closed points.",
                ],
            },
        },
        {
            "title": {"bn": "দ্বিঘাত অসমতা", "en": "Quadratic Inequalities"},
            "points": {
                "bn": [
                    "প্রথমে সংশ্লিষ্ট সমীকরণের মূল বের করি।",
                    "(x − a)(x − b) < 0 হলে সমাধান a < x < b (মূলদ্বয়ের মধ্যবর্তী)।",
                    "(x − a)(x − b) > 0 হলে সমাধান x < a অথবা x > b (বাইরের অংশ)।",
                    "সংখ্যারেখায় পরীক্ষা-বিন্দু দিয়ে চিহ্ন নির্ণয় করা যায়।",
                ],
                "en": [
                    "First find the roots of the related equation.",
                    "(x − a)(x − b) < 0 gives a < x < b (between the roots).",
                    "(x − a)(x − b) > 0 gives x < a or x > b (outside the roots).",
                    "Test points on a number line determine the signs.",
                ],
            },
        },
        {
            "title": {"bn": "পরমমান অসমতা", "en": "Modulus Inequalities"},
            "points": {
                "bn": [
                    "|x| < a ⟺ −a < x < a (a > 0)।",
                    "|x| > a ⟺ x < −a অথবা x > a।",
                    "|x − c| < a ⟺ c − a < x < c + a।",
                ],
                "en": [
                    "|x| < a ⟺ −a < x < a (a > 0).",
                    "|x| > a ⟺ x < −a or x > a.",
                    "|x − c| < a ⟺ c − a < x < c + a.",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("ঋণাত্মক গুণ", "a < b এবং c < 0 ⟹ ac > bc"),
            ("দ্বিঘাত < ০", "(x−a)(x−b) < 0 ⟹ a < x < b"),
            ("দ্বিঘাত > ০", "(x−a)(x−b) > 0 ⟹ x < a বা x > b"),
            ("পরমমান <", "|x| < a ⟺ −a < x < a"),
            ("পরমমান >", "|x| > a ⟺ x < −a বা x > a"),
            ("স্থানান্তর", "|x − c| < a ⟺ c−a < x < c+a"),
        ],
        "en": [
            ("Negative factor", "a < b and c < 0 ⟹ ac > bc"),
            ("Quadratic < 0", "(x−a)(x−b) < 0 ⟹ a < x < b"),
            ("Quadratic > 0", "(x−a)(x−b) > 0 ⟹ x < a or x > b"),
            ("Modulus <", "|x| < a ⟺ −a < x < a"),
            ("Modulus >", "|x| > a ⟺ x < −a or x > a"),
            ("Shifted", "|x − c| < a ⟺ c−a < x < c+a"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "সমাধান কর ও সংখ্যারেখায় দেখাও: 2x − 3 ≤ 7।", "en": "Solve and show on a number line: 2x − 3 ≤ 7."},
            "std": {"bn": {"steps": ["2x ≤ 10।", "x ≤ 5।", "সমাধান সেট = {x : x ≤ 5}।"], "answer": "x ≤ 5"}, "en": {"steps": ["2x ≤ 10.", "x ≤ 5.", "Solution set = {x : x ≤ 5}."], "answer": "x ≤ 5"}},
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "সমাধান কর: x² − 5x + 6 < 0।", "en": "Solve: x² − 5x + 6 < 0."},
            "std": {"bn": {"steps": ["x² − 5x + 6 = (x − 2)(x − 3)।", "মূল 2 ও 3।", "(x−2)(x−3) < 0 ⟹ 2 < x < 3।", "যাচাই x=2.5: (0.5)(−0.5) = −0.25 < 0 ✓।"], "answer": "2 < x < 3"}, "en": {"steps": ["x² − 5x + 6 = (x − 2)(x − 3).", "Roots 2 and 3.", "(x−2)(x−3) < 0 ⟹ 2 < x < 3.", "Check x=2.5: (0.5)(−0.5) = −0.25 < 0 ✓."], "answer": "2 < x < 3"}},
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ৬.১ — প্রশ্ন ২", "en": "Exercise 6.1 — Q2"},
            "statement": {"bn": "সমাধান কর: |x − 2| < 4।", "en": "Solve: |x − 2| < 4."},
            "std": {"bn": {"steps": ["−4 < x − 2 < 4।", "−2 < x < 6।"], "answer": "−2 < x < 6"}, "en": {"steps": ["−4 < x − 2 < 4.", "−2 < x < 6."], "answer": "−2 < x < 6"}},
        },
        {
            "title": {"bn": "অনুশীলনী ৬.২ — প্রশ্ন ৩", "en": "Exercise 6.2 — Q3"},
            "statement": {"bn": "সমাধান কর: x² − 4 ≥ 0।", "en": "Solve: x² − 4 ≥ 0."},
            "std": {"bn": {"steps": ["(x − 2)(x + 2) ≥ 0।", "মূল −2 ও 2; বাইরের অংশ গ্রহণ করি।", "x ≤ −2 অথবা x ≥ 2।"], "answer": "x ≤ −2 বা x ≥ 2"}, "en": {"steps": ["(x − 2)(x + 2) ≥ 0.", "Roots −2 and 2; take the outside.", "x ≤ −2 or x ≥ 2."], "answer": "x ≤ −2 or x ≥ 2"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "ঋণাত্মক সংখ্যা দিয়ে গুণ করলে অসমতার চিহ্ন—", "en": "Multiplying an inequality by a negative number:"}, "options": {"bn": ["ক) অপরিবর্তিত", "খ) উল্টে যায়", "গ) শূন্য হয়", "ঘ) অজানা"], "en": ["A) unchanged", "B) flips", "C) becomes zero", "D) unknown"]}, "answer": {"bn": "খ) উল্টে যায়", "en": "B) flips"}, "solve": {"bn": ["a<b, c<0 ⟹ ac>bc।"], "en": ["a<b, c<0 ⟹ ac>bc."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "|x| < 3-এর সমাধান কোনটি?", "en": "Solution of |x| < 3?"}, "options": {"bn": ["ক) x < 3", "খ) −3 < x < 3", "গ) x > −3", "ঘ) x ≤ 3"], "en": ["A) x < 3", "B) −3 < x < 3", "C) x > −3", "D) x ≤ 3"]}, "answer": {"bn": "খ) −3 < x < 3", "en": "B) −3 < x < 3"}, "solve": {"bn": ["|x| < a ⟹ −a < x < a।"], "en": ["|x| < a ⟹ −a < x < a."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "x² < 9-এর সমাধান কোনটি?", "en": "Solution of x² < 9?"}, "options": {"bn": ["ক) x < 3", "খ) −3 < x < 3", "গ) x > 3", "ঘ) x < −3"], "en": ["A) x < 3", "B) −3 < x < 3", "C) x > 3", "D) x < −3"]}, "answer": {"bn": "খ) −3 < x < 3", "en": "B) −3 < x < 3"}, "solve": {"bn": ["x² < 9 ⟺ |x| < 3 ⟺ −3 < x < 3।"], "en": ["x² < 9 ⟺ |x| < 3 ⟺ −3 < x < 3."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "(ক) সমাধান কর: 3x − 2 < 7। (খ) সমাধান কর: x² − 7x + 10 < 0। (গ) |x − 1| ≤ 2-এর সমাধান সেট লেখ।", "en": "(a) Solve 3x − 2 < 7. (b) Solve x² − 7x + 10 < 0. (c) Write the solution set of |x − 1| ≤ 2."},
            "std": {
                "bn": {"steps": ["(ক) 3x < 9 ⟹ x < 3।", "(খ) (x−2)(x−5) < 0 ⟹ 2 < x < 5।", "(গ) −2 ≤ x−1 ≤ 2 ⟹ −1 ≤ x ≤ 3।"], "answer": "x<3; 2<x<5; −1≤x≤3"},
                "en": {"steps": ["(a) 3x < 9 ⟹ x < 3.", "(b) (x−2)(x−5) < 0 ⟹ 2 < x < 5.", "(c) −2 ≤ x−1 ≤ 2 ⟹ −1 ≤ x ≤ 3."], "answer": "x<3; 2<x<5; −1≤x≤3"},
            },
        },
    ],
    "alerts": {
        "bn": [("চিহ্নে:", "ঋণাত্মক দিয়ে গুণ/ভাগে অসমতার দিক উল্টাতে ভুলো না।"), ("দ্বিঘাতে:", "< হলে ভেতরে, > হলে বাইরে — গুলিয়ে ফেলো না।"), ("পরমমানে:", "|x−c|<a-তে c যোগ/বিয়োগ করতে ভুলো না।")],
        "en": [("Signs:", "Flip the inequality when multiplying/dividing by a negative."), ("Quadratics:", "< means between roots, > means outside — do not swap."), ("Modulus:", "Do not forget to add/subtract c in |x−c|<a.")],
    },
    "revision": {"bn": ["অসমতার ধর্ম ও চিহ্ন-পরিবর্তন।", "দ্বিঘাত: মূল বের করে ভেতর/বাইরের অংশ।", "|x|<a ⟺ −a<x<a; |x|>a ⟺ x<−a বা x>a।", "সংখ্যারেখায় সমাধান সেট।"], "en": ["Inequality properties and sign flips.", "Quadratics: roots then inside/outside.", "|x|<a ⟺ −a<x<a; |x|>a ⟺ x<−a or x>a.", "Solution sets on the number line."]},
    "stats": {"bn": ["মূল ধারণা: ৩ স্লাইড।", "সূত্র: ৬টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 3 slides.", "Formulas: 6.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
