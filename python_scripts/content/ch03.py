# -*- coding: utf-8 -*-
"""Chapter 3 — Geometry (জ্যামিতি). NCTB 2026, pp. 63-81 (BN) / 68-89 (EN)."""

CHAPTER = {
    "num": 3, "num_bn": "৩", "num_en": "3",
    "title": {"bn": "জ্যামিতি", "en": "Geometry"},
    "pages": {"bn": "৬৩–৮১", "en": "68–89"},
    "objectives": {
        "bn": [
            "রেখা, কোণ ও ত্রিভুজের মৌলিক ধর্ম ব্যাখ্যা করতে পারবে।",
            "ত্রিভুজের সর্বসমতার শর্ত (SSS, SAS, ASA, RHS) প্রয়োগ করতে পারবে।",
            "সদৃশ ত্রিভুজ ও ক্ষেত্রফলের অনুপাত ব্যবহার করতে পারবে।",
            "পিথাগোরাসের উপপাদ্য ও তার বিপরীত উপপাদ্য প্রমাণ ও প্রয়োগ করতে পারবে।",
        ],
        "en": [
            "Explain basic properties of lines, angles and triangles.",
            "Apply triangle congruence criteria (SSS, SAS, ASA, RHS).",
            "Use similar triangles and the ratio of their areas.",
            "Prove and apply Pythagoras' theorem and its converse.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "রেখা, কোণ ও ত্রিভুজ", "en": "Lines, Angles, Triangles"},
            "points": {
                "bn": [
                    "সমান্তরাল রেখার ছেদক: অনুরূপ কোণ সমান, একান্তর কোণ সমান।",
                    "ত্রিভুজের তিন কোণের সমষ্টি = 180°।",
                    "বহিঃকোণ = অন্তঃস্থ বিপরীত দুই কোণের সমষ্টি।",
                    "সরলরেখার উপর কোণ = 180°; বিন্দুর চারপাশে = 360°।",
                ],
                "en": [
                    "Transversal on parallel lines: corresponding angles equal, alternate angles equal.",
                    "Sum of the three angles of a triangle = 180°.",
                    "Exterior angle = sum of the two interior opposite angles.",
                    "Angles on a straight line = 180°; around a point = 360°.",
                ],
            },
        },
        {
            "title": {"bn": "সর্বসমতা ও সদৃশতা", "en": "Congruence & Similarity"},
            "points": {
                "bn": [
                    "সর্বসমতার শর্ত: SSS, SAS, ASA, RHS — তিনটি অনুরূপ অংশ যথাস্থানে সমান হলেই চলে।",
                    "সদৃশ ত্রিভুজ: অনুরূপ কোণ সমান (AA), অনুরূপ বাহু সমানুপাতিক।",
                    "সদৃশ ত্রিভুজের ক্ষেত্রফলের অনুপাত = অনুরূপ বাহুর অনুপাতের বর্গ।",
                    "সর্বসম = সদৃশ ও সমান আকার; সদৃশ = একই আকৃতি, ভিন্ন আকার হতে পারে।",
                ],
                "en": [
                    "Congruence: SSS, SAS, ASA, RHS — three matching parts in the right position.",
                    "Similar triangles: corresponding angles equal (AA), corresponding sides proportional.",
                    "Ratio of areas of similar triangles = square of the ratio of corresponding sides.",
                    "Congruent = similar and same size; similar = same shape, size may differ.",
                ],
            },
        },
        {
            "title": {"bn": "পিথাগোরাসের উপপাদ্য", "en": "Pythagoras' Theorem"},
            "points": {
                "bn": [
                    "সমকোণী ত্রিভুজে অতিভুজ² = ভূমি² + লম্ব²।",
                    "বিপরীত উপপাদ্য: বাহু তিনটি a² + b² = c² মেনে চললে ত্রিভুজটি সমকোণী।",
                    "মধ্যমা উপপাদ্য (অ্যাপোলোনিয়াস): AB² + AC² = 2(AM² + BM²)।",
                    "সাধারণ ত্রিভুজের ক্ষেত্রফল = ½ × ভূমি × উচ্চতা।",
                ],
                "en": [
                    "In a right triangle: hypotenuse² = base² + perpendicular².",
                    "Converse: if a² + b² = c² for the sides, the triangle is right-angled.",
                    "Median (Apollonius) theorem: AB² + AC² = 2(AM² + BM²).",
                    "Area of a triangle = ½ × base × height.",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("কোণের সমষ্টি", "∠A + ∠B + ∠C = 180°"),
            ("বহিঃকোণ", "বহিঃকোণ = অন্তঃস্থ বিপরীত দুই কোণের সমষ্টি"),
            ("পিথাগোরাস", "অতিভুজ² = ভূমি² + লম্ব²"),
            ("সদৃশ ক্ষেত্রফল", "A₁ : A₂ = a₁² : a₂²"),
            ("মধ্যমা", "AB² + AC² = 2(AM² + BM²)"),
            ("ত্রিভুজের ক্ষেত্রফল", "Δ = ½ × ভূমি × উচ্চতা"),
        ],
        "en": [
            ("Angle sum", "∠A + ∠B + ∠C = 180°"),
            ("Exterior angle", "exterior = sum of two interior opposite angles"),
            ("Pythagoras", "hypotenuse² = base² + perpendicular²"),
            ("Similar areas", "A₁ : A₂ = a₁² : a₂²"),
            ("Median", "AB² + AC² = 2(AM² + BM²)"),
            ("Triangle area", "Δ = ½ × base × height"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {
                "bn": "একটি সমকোণী ত্রিভুজের ভূমি 3 cm ও লম্ব 4 cm হলে অতিভুজ নির্ণয় কর।",
                "en": "A right triangle has base 3 cm and perpendicular 4 cm. Find the hypotenuse.",
            },
            "given": {"bn": "ভূমি = 3, লম্ব = 4", "en": "base = 3, perpendicular = 4"},
            "ask": {"bn": "অতিভুজ", "en": "hypotenuse"},
            "std": {
                "bn": {"steps": ["পিথাগোরাস: অতিভুজ² = 3² + 4² = 9 + 16 = 25।", "অতিভুজ = √25 = 5 cm।", "যাচাই: 5² = 9 + 16 ✓।"], "answer": "5 cm"},
                "en": {"steps": ["Pythagoras: hypotenuse² = 3² + 4² = 9 + 16 = 25.", "hypotenuse = √25 = 5 cm.", "Check: 5² = 9 + 16 ✓."], "answer": "5 cm"},
            },
            "fast": {
                "bn": {"steps": ["3-4-5 পিথাগোরীয় ত্রয়ী চেনা।"], "answer": "5 cm"},
                "en": {"steps": ["Recognise the 3-4-5 Pythagorean triple."], "answer": "5 cm"},
            },
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {
                "bn": "প্রমাণ কর: ত্রিভুজের একটি বহিঃকোণ তার অন্তঃস্থ বিপরীত দুই কোণের সমষ্টির সমান।",
                "en": "Prove that an exterior angle of a triangle equals the sum of the two interior opposite angles.",
            },
            "std": {
                "bn": {
                    "steps": [
                        "মনে করি △ABC-তে BC বর্ধিত করলে বহিঃকোণ ∠ACD তৈরি হয়।",
                        "∠ABC + ∠BAC + ∠ACB = 180° (কোণসমষ্টি)।",
                        "∠ACB + ∠ACD = 180° (সরলরেখা)।",
                        "উভয় থেকে ∠ACB বিয়োগ: ∠ACD = ∠ABC + ∠BAC। (প্রমাণিত)",
                    ],
                    "answer": "∠ACD = ∠ABC + ∠BAC",
                },
                "en": {
                    "steps": [
                        "In △ABC extend BC to D, forming exterior angle ∠ACD.",
                        "∠ABC + ∠BAC + ∠ACB = 180° (angle sum).",
                        "∠ACB + ∠ACD = 180° (straight line).",
                        "Subtract ∠ACB: ∠ACD = ∠ABC + ∠BAC. (Proved)",
                    ],
                    "answer": "∠ACD = ∠ABC + ∠BAC",
                },
            },
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ৩.১ — প্রশ্ন ২", "en": "Exercise 3.1 — Q2"},
            "statement": {
                "bn": "5 cm, 12 cm ও 13 cm বাহুবিশিষ্ট ত্রিভুজটি সমকোণী কি না যাচাই কর।",
                "en": "Check whether a triangle with sides 5 cm, 12 cm and 13 cm is right-angled.",
            },
            "std": {"bn": {"steps": ["5² + 12² = 25 + 144 = 169।", "13² = 169।", "যেহেতু 5² + 12² = 13², ত্রিভুজটি সমকোণী।"], "answer": "সমকোণী"}, "en": {"steps": ["5² + 12² = 25 + 144 = 169.", "13² = 169.", "Since 5² + 12² = 13², it is right-angled."], "answer": "Right-angled"}},
        },
        {
            "title": {"bn": "অনুশীলনী ৩.২ — প্রশ্ন ৪", "en": "Exercise 3.2 — Q4"},
            "statement": {
                "bn": "দুটি সদৃশ ত্রিভুজের অনুরূপ বাহুর অনুপাত 2 : 3; ছোটটির ক্ষেত্রফল 20 বর্গ একক হলে বড়টির ক্ষেত্রফল নির্ণয় কর।",
                "en": "Two similar triangles have corresponding sides in ratio 2 : 3. If the smaller area is 20 sq units, find the larger area.",
            },
            "std": {"bn": {"steps": ["ক্ষেত্রফলের অনুপাত = 2² : 3² = 4 : 9।", "20 / A = 4/9 ⟹ A = 20 × 9/4 = 45।"], "answer": "45 বর্গ একক"}, "en": {"steps": ["Area ratio = 2² : 3² = 4 : 9.", "20 / A = 4/9 ⟹ A = 20 × 9/4 = 45."], "answer": "45 sq units"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "ত্রিভুজের তিন কোণের সমষ্টি কত?", "en": "The sum of the three angles of a triangle is:"}, "options": {"bn": ["ক) 90°", "খ) 180°", "গ) 360°", "ঘ) 270°"], "en": ["A) 90°", "B) 180°", "C) 360°", "D) 270°"]}, "answer": {"bn": "খ) 180°", "en": "B) 180°"}, "solve": {"bn": ["মৌলিক ধর্ম: 180°।"], "en": ["Basic property: 180°."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "নিচের কোনটি সর্বসমতার শর্ত নয়?", "en": "Which is NOT a congruence criterion?"}, "options": {"bn": ["ক) SSS", "খ) SAS", "গ) AAA", "ঘ) RHS"], "en": ["A) SSS", "B) SAS", "C) AAA", "D) RHS"]}, "answer": {"bn": "গ) AAA", "en": "C) AAA"}, "solve": {"bn": ["AAA সদৃশতা দেয়, সর্বসমতা নিশ্চিত করে না।"], "en": ["AAA gives similarity, not congruence."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "সমকোণী ত্রিভুজে অতিভুজ 10, ভূমি 6 হলে লম্ব কত?", "en": "If hypotenuse = 10 and base = 6, the perpendicular is:"}, "options": {"bn": ["ক) 8", "খ) 7", "গ) 6", "ঘ) 4"], "en": ["A) 8", "B) 7", "C) 6", "D) 4"]}, "answer": {"bn": "ক) 8", "en": "A) 8"}, "solve": {"bn": ["লম্ব = √(10² − 6²) = √64 = 8।"], "en": ["perpendicular = √(10² − 6²) = √64 = 8."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "△ABC সমকোণী, ∠B = 90°, AB = 6 cm, BC = 8 cm। (ক) AC নির্ণয় কর। (খ) ত্রিভুজের ক্ষেত্রফল নির্ণয় কর। (গ) পিথাগোরাসের সূত্রটি যাচাই কর।", "en": "△ABC is right-angled at B with AB = 6 cm, BC = 8 cm. (a) Find AC. (b) Find the area. (c) Verify Pythagoras' theorem."},
            "std": {
                "bn": {"steps": ["(ক) AC² = 6² + 8² = 100 ⟹ AC = 10 cm।", "(খ) ক্ষেত্রফল = ½ × 6 × 8 = 24 বর্গ সেমি।", "(গ) 6² + 8² = 36 + 64 = 100 = 10² ✓।"], "answer": "AC = 10 cm, ক্ষেত্রফল 24 বর্গ সেমি"},
                "en": {"steps": ["(a) AC² = 6² + 8² = 100 ⟹ AC = 10 cm.", "(b) Area = ½ × 6 × 8 = 24 cm².", "(c) 6² + 8² = 36 + 64 = 100 = 10² ✓."], "answer": "AC = 10 cm, area 24 cm²"},
            },
        },
    ],
    "alerts": {
        "bn": [("সর্বসমতায়:", "তিনটি অংশ সমান হলেই হয় না; যথাস্থানে (অন্তর্ভুক্ত কোণ) হতে হবে।"), ("সদৃশতায়:", "ক্ষেত্রফলের অনুপাতে বাহুর অনুপাতের বর্গ নিতে ভুলো না।"), ("চিত্র ছাড়া:", "প্রমাণে প্রতিটি ধাপের যুক্তি ও কারণ লেখো।")],
        "en": [("Congruence:", "Three equal parts must be in the right position (included angle)."), ("Similarity:", "Remember to square the side ratio for areas."), ("Proofs:", "State a reason for every step.")],
    },
    "revision": {
        "bn": ["কোণসমষ্টি 180°, বহিঃকোণ = দুই অন্তঃস্থ বিপরীত কোণের সমষ্টি।", "সর্বসমতা: SSS, SAS, ASA, RHS।", "সদৃশ ক্ষেত্রফল অনুপাত = বাহুর অনুপাত²।", "পিথাগোরাস ও বিপরীত উপপাদ্য।"],
        "en": ["Angle sum 180°; exterior angle = sum of two interior opposite angles.", "Congruence: SSS, SAS, ASA, RHS.", "Similar area ratio = (side ratio)².", "Pythagoras and its converse."],
    },
    "stats": {"bn": ["মূল ধারণা: ৩ স্লাইড।", "সূত্র/উপপাদ্য: ৬টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 3 slides.", "Theorems/formulas: 6.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
