# -*- coding: utf-8 -*-
"""Chapter 14 — Probability (সম্ভাবনা). NCTB 2026, pp. 306-327 (BN) / 326-354 (EN)."""

CHAPTER = {
    "num": 14, "num_bn": "১৪", "num_en": "14",
    "title": {"bn": "সম্ভাবনা", "en": "Probability"},
    "pages": {"bn": "৩০৬–৩২৬", "en": "326–354"},
    "objectives": {
        "bn": [
            "নমুনাক্ষেত্র ও ঘটনা চিহ্নিত করতে পারবে।",
            "শাস্ত্রীয় সম্ভাবনা P(A) = n(A)/n(S) প্রয়োগ করতে পারবে।",
            "যোগ সূত্র ও পূরক ঘটনা ব্যবহার করতে পারবে।",
            "স্বাধীন ও শর্তাধীন সম্ভাবনা নির্ণয় করতে পারবে।",
        ],
        "en": [
            "Identify sample spaces and events.",
            "Apply classical probability P(A) = n(A)/n(S).",
            "Use the addition rule and complementary events.",
            "Find independent and conditional probabilities.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "নমুনাক্ষেত্র ও ঘটনা", "en": "Sample Space & Events"},
            "points": {
                "bn": [
                    "নমুনাক্ষেত্র S = সম্ভাব্য সব ফলাফলের সেট।",
                    "ঘটনা A ⊆ S; n(A) = অনুকূল ফলাফল সংখ্যা।",
                    "শাস্ত্রীয় সম্ভাবনা P(A) = n(A)/n(S)।",
                    "0 ≤ P(A) ≤ 1; নিশ্চিত ঘটনা P = 1, অসম্ভব P = 0।",
                ],
                "en": [
                    "Sample space S = set of all possible outcomes.",
                    "Event A ⊆ S; n(A) = number of favourable outcomes.",
                    "Classical probability P(A) = n(A)/n(S).",
                    "0 ≤ P(A) ≤ 1; certain event P = 1, impossible P = 0.",
                ],
            },
        },
        {
            "title": {"bn": "যোগ ও পূরক সূত্র", "en": "Addition & Complement"},
            "points": {
                "bn": [
                    "P(A′) = 1 − P(A)।",
                    "P(A ∪ B) = P(A) + P(B) − P(A ∩ B)।",
                    "বিচ্ছিন্ন (mutually exclusive) হলে P(A ∩ B) = 0।",
                    "স্বাধীন হলে P(A ∩ B) = P(A)·P(B)।",
                ],
                "en": [
                    "P(A′) = 1 − P(A).",
                    "P(A ∪ B) = P(A) + P(B) − P(A ∩ B).",
                    "If mutually exclusive, P(A ∩ B) = 0.",
                    "If independent, P(A ∩ B) = P(A)·P(B).",
                ],
            },
        },
        {
            "title": {"bn": "শর্তাধীন সম্ভাবনা", "en": "Conditional Probability"},
            "points": {
                "bn": [
                    "P(A|B) = P(A ∩ B)/P(B), P(B) > 0।",
                    "স্বাধীন ঘটনায় P(A|B) = P(A)।",
                    "বৃক্ষচিত্র বা সারণি দিয়ে ধাপে ধাপে সম্ভাবনা বের করা যায়।",
                ],
                "en": [
                    "P(A|B) = P(A ∩ B)/P(B), P(B) > 0.",
                    "For independent events P(A|B) = P(A).",
                    "Tree diagrams or tables help compute step-by-step probabilities.",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("শাস্ত্রীয়", "P(A) = n(A)/n(S)"),
            ("সীমা", "0 ≤ P(A) ≤ 1"),
            ("পূরক", "P(A′) = 1 − P(A)"),
            ("যোগ", "P(A∪B) = P(A)+P(B) − P(A∩B)"),
            ("বিচ্ছিন্ন", "P(A∩B) = 0"),
            ("স্বাধীন", "P(A∩B) = P(A)·P(B)"),
            ("শর্তাধীন", "P(A|B) = P(A∩B)/P(B)"),
        ],
        "en": [
            ("Classical", "P(A) = n(A)/n(S)"),
            ("Range", "0 ≤ P(A) ≤ 1"),
            ("Complement", "P(A′) = 1 − P(A)"),
            ("Addition", "P(A∪B) = P(A)+P(B) − P(A∩B)"),
            ("Exclusive", "P(A∩B) = 0"),
            ("Independent", "P(A∩B) = P(A)·P(B)"),
            ("Conditional", "P(A|B) = P(A∩B)/P(B)"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "একটি ছক্কা একবার নিক্ষেপে জোড় সংখ্যা আসার সম্ভাবনা নির্ণয় কর।", "en": "A die is thrown once. Find the probability of an even number."},
            "std": {"bn": {"steps": ["S = {1,2,3,4,5,6}, n(S) = 6।", "জোড় A = {2,4,6}, n(A) = 3।", "P(A) = 3/6 = 1/2।"], "answer": "1/2"}, "en": {"steps": ["S = {1,2,3,4,5,6}, n(S) = 6.", "Even A = {2,4,6}, n(A) = 3.", "P(A) = 3/6 = 1/2."], "answer": "1/2"}},
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "দুটি ছক্কা একসাথে নিক্ষেপে যোগফল 8 হওয়ার সম্ভাবনা কত?", "en": "Two dice are thrown together. Find the probability the sum is 8."},
            "std": {"bn": {"steps": ["n(S) = 36।", "যোগফল 8: (2,6),(3,5),(4,4),(5,3),(6,2) ⟹ 5টি।", "P = 5/36।"], "answer": "5/36"}, "en": {"steps": ["n(S) = 36.", "Sum 8: (2,6),(3,5),(4,4),(5,3),(6,2) ⟹ 5 outcomes.", "P = 5/36."], "answer": "5/36"}},
            "fast": {"bn": {"steps": ["36টি ফলাফলের তালিকা ছাড়াই যোগফল 8-এর জোড়া গুনে ফেলি: 5টি।", "P = 5/36।"], "answer": "5/36"}, "en": {"steps": ["Count pairs summing to 8 directly: 5.", "P = 5/36."], "answer": "5/36"}},
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ১৪.১ — প্রশ্ন ১", "en": "Exercise 14.1 — Q1"},
            "statement": {"bn": "একটি মুদ্রা দুবার নিক্ষেপে দুইবারই হেড আসার সম্ভাবনা কত?", "en": "A coin is tossed twice. Find the probability of two heads."},
            "std": {"bn": {"steps": ["S = {HH, HT, TH, TT}, n(S) = 4।", "অনুকূল = {HH}, n = 1।", "P = 1/4।"], "answer": "1/4"}, "en": {"steps": ["S = {HH, HT, TH, TT}, n(S) = 4.", "Favourable = {HH}, n = 1.", "P = 1/4."], "answer": "1/4"}},
        },
        {
            "title": {"bn": "অনুশীলনী ১৪.২ — প্রশ্ন ৩", "en": "Exercise 14.2 — Q3"},
            "statement": {"bn": "52 তাসের একটি প্যাকেট থেকে একটি তাস নিলে সেটি রাজা হওয়ার সম্ভাবনা কত?", "en": "A card is drawn from a 52-card pack. Find the probability it is a king."},
            "std": {"bn": {"steps": ["n(S) = 52।", "রাজা = 4টি।", "P = 4/52 = 1/13।"], "answer": "1/13"}, "en": {"steps": ["n(S) = 52.", "Kings = 4.", "P = 4/52 = 1/13."], "answer": "1/13"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "সম্ভাবনার মান সর্বদা—", "en": "Probability always lies:"}, "options": {"bn": ["ক) 0 থেকে 1", "খ) −1 থেকে 1", "গ) 0 থেকে ∞", "ঘ) যেকোনো বাস্তব"], "en": ["A) 0 to 1", "B) −1 to 1", "C) 0 to ∞", "D) any real"]}, "answer": {"bn": "ক) 0 থেকে 1", "en": "A) 0 to 1"}, "solve": {"bn": ["0 ≤ P(A) ≤ 1।"], "en": ["0 ≤ P(A) ≤ 1."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "P(A) = 0.3 হলে P(A′) = কত?", "en": "If P(A) = 0.3, then P(A′) = ?"}, "options": {"bn": ["ক) 0.3", "খ) 0.7", "গ) 1.3", "ঘ) −0.3"], "en": ["A) 0.3", "B) 0.7", "C) 1.3", "D) −0.3"]}, "answer": {"bn": "খ) 0.7", "en": "B) 0.7"}, "solve": {"bn": ["P(A′) = 1 − 0.3 = 0.7।"], "en": ["P(A′) = 1 − 0.3 = 0.7."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "বিচ্ছিন্ন ঘটনার ক্ষেত্রে P(A∩B) = কত?", "en": "For mutually exclusive events P(A∩B) = ?"}, "options": {"bn": ["ক) 0", "খ) 1", "গ) P(A)P(B)", "ঘ) P(A)+P(B)"], "en": ["A) 0", "B) 1", "C) P(A)P(B)", "D) P(A)+P(B)"]}, "answer": {"bn": "ক) 0", "en": "A) 0"}, "solve": {"bn": ["একসাথে ঘটে না ⟹ ছেদ শূন্য।"], "en": ["They cannot occur together ⟹ intersection is empty."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "একটি পাত্রে 3টি লাল ও 2টি নীল বল আছে। (ক) একটি বল তুললে লাল হওয়ার সম্ভাবনা কত? (খ) নীল না হওয়ার সম্ভাবনা কত? (গ) পরপর দুটি বল (প্রতিস্থাপনসহ) তুললে দুটিই লাল হওয়ার সম্ভাবনা কত?", "en": "A bag has 3 red and 2 blue balls. (a) Probability a drawn ball is red? (b) Probability it is not blue? (c) With replacement, probability both of two draws are red?"},
            "std": {
                "bn": {"steps": ["(ক) P(লাল) = 3/5।", "(খ) P(নীল) = 2/5 ⟹ P(নীল নয়) = 1 − 2/5 = 3/5।", "(গ) প্রতিস্থাপনসহ: P = (3/5)(3/5) = 9/25।"], "answer": "3/5; 3/5; 9/25"},
                "en": {"steps": ["(a) P(red) = 3/5.", "(b) P(blue) = 2/5 ⟹ P(not blue) = 1 − 2/5 = 3/5.", "(c) With replacement: P = (3/5)(3/5) = 9/25."], "answer": "3/5; 3/5; 9/25"},
            },
        },
    ],
    "alerts": {
        "bn": [("নমুনাক্ষেত্রে:", "n(S) সঠিকভাবে গণনা করো (দুই ছক্কা = 36)।"), ("প্রতিস্থাপনে:", "প্রতিস্থাপন আছে না নেই দেখে দ্বিতীয় ড্রয়ের হর ঠিক করো।"), ("পূরকে:", "'নয়' দেখলে 1−P ব্যবহার করা দ্রুত।")],
        "en": [("Sample space:", "Count n(S) correctly (two dice = 36)."), ("Replacement:", "Check with/without replacement before setting the second denominator."), ("Complement:", "For 'not', using 1−P is faster.")],
    },
    "revision": {"bn": ["P(A) = n(A)/n(S), 0≤P≤1।", "P(A′)=1−P(A)।", "P(A∪B)=P(A)+P(B)−P(A∩B)।", "স্বাধীন হলে গুণ; শর্তাধীন P(A|B) = P(A∩B)/P(B)।"], "en": ["P(A) = n(A)/n(S), 0≤P≤1.", "P(A′)=1−P(A).", "P(A∪B)=P(A)+P(B)−P(A∩B).", "Multiply if independent; conditional P(A|B) = P(A∩B)/P(B)."]},
    "stats": {"bn": ["মূল ধারণা: ৩ স্লাইড।", "সূত্র: ৭টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 3 slides.", "Formulas: 7.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
