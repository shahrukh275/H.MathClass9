# -*- coding: utf-8 -*-
"""Chapter 11 — Coordinate Geometry (স্থানাঙ্ক জ্যামিতি). NCTB 2026, pp. 239-270 (BN) / 252-287 (EN)."""

CHAPTER = {
    "num": 11, "num_bn": "১১", "num_en": "11",
    "title": {"bn": "স্থানাঙ্ক জ্যামিতি", "en": "Coordinate Geometry"},
    "pages": {"bn": "২৩৯–২৭০", "en": "252–287"},
    "objectives": {
        "bn": [
            "দুই বিন্দুর দূরত্ব ও মধ্যবিন্দু নির্ণয় করতে পারবে।",
            "অন্তর্বিভাজন সূত্র প্রয়োগ করতে পারবে।",
            "সরলরেখার ঢাল ও সমীকরণ নির্ণয় করতে পারবে।",
            "ত্রিভুজের ক্ষেত্রফল ও বিন্দু-রেখার দূরত্ব নির্ণয় করতে পারবে।",
        ],
        "en": [
            "Find the distance and midpoint of two points.",
            "Apply the section formula.",
            "Find the slope and equation of a straight line.",
            "Find the area of a triangle and the distance from a point to a line.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "দূরত্ব ও বিভাজন", "en": "Distance & Division"},
            "points": {
                "bn": [
                    "দূরত্ব: d = √((x₂−x₁)² + (y₂−y₁)²)।",
                    "মধ্যবিন্দু: ((x₁+x₂)/2, (y₁+y₂)/2)।",
                    "অন্তর্বিভাজন m:n-এ: ((mx₂+nx₁)/(m+n), (my₂+ny₁)/(m+n))।",
                ],
                "en": [
                    "Distance: d = √((x₂−x₁)² + (y₂−y₁)²).",
                    "Midpoint: ((x₁+x₂)/2, (y₁+y₂)/2).",
                    "Internal division m:n: ((mx₂+nx₁)/(m+n), (my₂+ny₁)/(m+n)).",
                ],
            },
        },
        {
            "title": {"bn": "সরলরেখা", "en": "Straight Lines"},
            "points": {
                "bn": [
                    "ঢাল m = (y₂−y₁)/(x₂−x₁)।",
                    "সমীকরণ: y = mx + c; y − y₁ = m(x − x₁)।",
                    "সমান্তরাল ⟺ m₁ = m₂; লম্ব ⟺ m₁·m₂ = −1।",
                    "ax + by + c = 0-এর ঢাল = −a/b।",
                ],
                "en": [
                    "Slope m = (y₂−y₁)/(x₂−x₁).",
                    "Equation: y = mx + c; y − y₁ = m(x − x₁).",
                    "Parallel ⟺ m₁ = m₂; perpendicular ⟺ m₁·m₂ = −1.",
                    "The slope of ax + by + c = 0 is −a/b.",
                ],
            },
        },
        {
            "title": {"bn": "ক্ষেত্রফল ও দূরত্ব", "en": "Area & Distance"},
            "points": {
                "bn": [
                    "ত্রিভুজের ক্ষেত্রফল = ½|x₁(y₂−y₃) + x₂(y₃−y₁) + x₃(y₁−y₂)|।",
                    "বিন্দু (x₀,y₀) থেকে ax+by+c=0 রেখার দূরত্ব = |ax₀+by₀+c|/√(a²+b²)।",
                    "বৃত্ত: (x−h)² + (y−k)² = r², কেন্দ্র (h,k), ব্যাসার্ধ r।",
                ],
                "en": [
                    "Area of triangle = ½|x₁(y₂−y₃) + x₂(y₃−y₁) + x₃(y₁−y₂)|.",
                    "Distance from (x₀,y₀) to ax+by+c=0 is |ax₀+by₀+c|/√(a²+b²).",
                    "Circle: (x−h)² + (y−k)² = r², centre (h,k), radius r.",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("দূরত্ব", "d = √((x₂−x₁)² + (y₂−y₁)²)"),
            ("মধ্যবিন্দু", "((x₁+x₂)/2, (y₁+y₂)/2)"),
            ("বিভাজন", "((mx₂+nx₁)/(m+n), (my₂+ny₁)/(m+n))"),
            ("ঢাল", "m = (y₂−y₁)/(x₂−x₁)"),
            ("রেখা", "y − y₁ = m(x − x₁)"),
            ("লম্ব শর্ত", "m₁·m₂ = −1"),
            ("বিন্দু-রেখা", "|ax₀+by₀+c|/√(a²+b²)"),
            ("ত্রিভুজের ক্ষেত্রফল", "½|x₁(y₂−y₃)+x₂(y₃−y₁)+x₃(y₁−y₂)|"),
        ],
        "en": [
            ("Distance", "d = √((x₂−x₁)² + (y₂−y₁)²)"),
            ("Midpoint", "((x₁+x₂)/2, (y₁+y₂)/2)"),
            ("Section", "((mx₂+nx₁)/(m+n), (my₂+ny₁)/(m+n))"),
            ("Slope", "m = (y₂−y₁)/(x₂−x₁)"),
            ("Line", "y − y₁ = m(x − x₁)"),
            ("Perpendicular", "m₁·m₂ = −1"),
            ("Point–line", "|ax₀+by₀+c|/√(a²+b²)"),
            ("Triangle area", "½|x₁(y₂−y₃)+x₂(y₃−y₁)+x₃(y₁−y₂)|"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "(1, 2) ও (4, 6) বিন্দুর দূরত্ব নির্ণয় কর।", "en": "Find the distance between (1, 2) and (4, 6)."},
            "std": {"bn": {"steps": ["d = √((4−1)² + (6−2)²)।", "= √(9 + 16) = √25।", "= 5 একক।"], "answer": "5 একক"}, "en": {"steps": ["d = √((4−1)² + (6−2)²).", "= √(9 + 16) = √25.", "= 5 units."], "answer": "5 units"}},
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "(2, 3) বিন্দুগামী এবং ঢাল 2 হলে সরলরেখার সমীকরণ নির্ণয় কর।", "en": "Find the equation of the line through (2, 3) with slope 2."},
            "std": {"bn": {"steps": ["y − 3 = 2(x − 2)।", "y − 3 = 2x − 4।", "y = 2x − 1।"], "answer": "y = 2x − 1"}, "en": {"steps": ["y − 3 = 2(x − 2).", "y − 3 = 2x − 4.", "y = 2x − 1."], "answer": "y = 2x − 1"}},
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ১১.১ — প্রশ্ন ২", "en": "Exercise 11.1 — Q2"},
            "statement": {"bn": "(1, 2) ও (5, 6)-এর মধ্যবিন্দু নির্ণয় কর।", "en": "Find the midpoint of (1, 2) and (5, 6)."},
            "std": {"bn": {"steps": ["x = (1+5)/2 = 3।", "y = (2+6)/2 = 4।", "মধ্যবিন্দু (3, 4)।"], "answer": "(3, 4)"}, "en": {"steps": ["x = (1+5)/2 = 3.", "y = (2+6)/2 = 4.", "Midpoint (3, 4)."], "answer": "(3, 4)"}},
        },
        {
            "title": {"bn": "অনুশীলনী ১১.২ — প্রশ্ন ৫", "en": "Exercise 11.2 — Q5"},
            "statement": {"bn": "(0,0), (4,0), (0,3) শীর্ষবিশিষ্ট ত্রিভুজের ক্ষেত্রফল নির্ণয় কর।", "en": "Find the area of the triangle with vertices (0,0), (4,0), (0,3)."},
            "std": {"bn": {"steps": ["ক্ষেত্রফল = ½|x₁(y₂−y₃)+x₂(y₃−y₁)+x₃(y₁−y₂)|।", "= ½|0(0−3)+4(3−0)+0(0−0)| = ½(12)।", "= 6 বর্গ একক।"], "answer": "6 বর্গ একক"}, "en": {"steps": ["Area = ½|x₁(y₂−y₃)+x₂(y₃−y₁)+x₃(y₁−y₂)|.", "= ½|0(0−3)+4(3−0)+0(0−0)| = ½(12).", "= 6 sq units."], "answer": "6 sq units"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "(0,0) ও (2,4) দিয়ে গমনকারী রেখার ঢাল কত?", "en": "Slope of the line through (0,0) and (2,4)?"}, "options": {"bn": ["ক) 1", "খ) 2", "গ) 1/2", "ঘ) 4"], "en": ["A) 1", "B) 2", "C) 1/2", "D) 4"]}, "answer": {"bn": "খ) 2", "en": "B) 2"}, "solve": {"bn": ["m = (4−0)/(2−0) = 2।"], "en": ["m = (4−0)/(2−0) = 2."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "লম্ব রেখার ঢালদ্বয়ের গুণফল—", "en": "Product of slopes of perpendicular lines is:"}, "options": {"bn": ["ক) 0", "খ) 1", "গ) −1", "ঘ) অনির্দিষ্ট"], "en": ["A) 0", "B) 1", "C) −1", "D) undefined"]}, "answer": {"bn": "গ) −1", "en": "C) −1"}, "solve": {"bn": ["m₁m₂ = −1।"], "en": ["m₁m₂ = −1."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "মূলবিন্দু থেকে (3,4)-এর দূরত্ব কত?", "en": "Distance from origin to (3,4)?"}, "options": {"bn": ["ক) 3", "খ) 4", "গ) 5", "ঘ) 7"], "en": ["A) 3", "B) 4", "C) 5", "D) 7"]}, "answer": {"bn": "গ) 5", "en": "C) 5"}, "solve": {"bn": ["√(3²+4²) = 5।"], "en": ["√(3²+4²) = 5."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "A(1,2), B(5,6) ও C(2,8)। (ক) AB-এর দূরত্ব নির্ণয় কর। (খ) △ABC-এর ক্ষেত্রফল নির্ণয় কর। (গ) AB রেখার সমীকরণ নির্ণয় কর।", "en": "A(1,2), B(5,6), C(2,8). (a) Find AB. (b) Find the area of △ABC. (c) Find the equation of AB."},
            "std": {
                "bn": {"steps": ["(ক) AB = √(4²+4²) = √32 = 4√2।", "(খ) ক্ষেত্রফল = ½|1(6−8)+5(8−2)+2(2−6)| = ½|−2+30−8| = ½(20) = 10।", "(গ) ঢাল = 4/4 = 1; y−2 = 1(x−1) ⟹ y = x + 1।"], "answer": "4√2; 10; y = x+1"},
                "en": {"steps": ["(a) AB = √(4²+4²) = √32 = 4√2.", "(b) Area = ½|1(6−8)+5(8−2)+2(2−6)| = ½|−2+30−8| = ½(20) = 10.", "(c) Slope = 4/4 = 1; y−2 = 1(x−1) ⟹ y = x + 1."], "answer": "4√2; 10; y = x+1"},
            },
        },
    ],
    "alerts": {
        "bn": [("চিহ্নে:", "দূরত্বের সূত্রে বর্গ থাকায় চিহ্ন স্বয়ংক্রিয় ঠিক হয়; বর্গমূলের আগে যোগ করো।"), ("ঢালে:", "উল্লম্ব রেখার ঢাল অসংজ্ঞায়িত।"), ("ক্ষেত্রফলে:", "পরমমান নাও, ক্ষেত্রফল ঋণাত্মক হয় না।")],
        "en": [("Signs:", "Squaring fixes signs inside the distance formula; add before the square root."), ("Slope:", "A vertical line has undefined slope."), ("Area:", "Take the absolute value; area is never negative.")],
    },
    "revision": {"bn": ["দূরত্ব, মধ্যবিন্দু, বিভাজন।", "ঢাল ও রেখার সমীকরণ।", "সমান্তরাল/লম্ব শর্ত।", "ক্ষেত্রফল ও বিন্দু-রেখার দূরত্ব।"], "en": ["Distance, midpoint, section.", "Slope and line equation.", "Parallel/perpendicular conditions.", "Area and point–line distance."]},
    "stats": {"bn": ["মূল ধারণা: ৩ স্লাইড।", "সূত্র: ৮টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 3 slides.", "Formulas: 8.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
