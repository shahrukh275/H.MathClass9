# -*- coding: utf-8 -*-
"""Chapter 12 — Planar Vector (সমতলীয় ভেক্টর). NCTB 2026, pp. 271-286 (BN) / 288-304 (EN)."""

CHAPTER = {
    "num": 12, "num_bn": "১২", "num_en": "12",
    "title": {"bn": "সমতলীয় ভেক্টর", "en": "Planar Vector"},
    "pages": {"bn": "২৭১–২৮৬", "en": "288–304"},
    "objectives": {
        "bn": [
            "ভেক্টর ও স্কেলারের পার্থক্য বুঝতে পারবে।",
            "ভেক্টরের মান, দিক ও উপাংশ নির্ণয় করতে পারবে।",
            "ভেক্টরের যোগ, বিয়োগ ও একক ভেক্টর নির্ণয় করতে পারবে।",
            "ডট গুণফল ব্যবহার করে কোণ ও লম্বতা নির্ণয় করতে পারবে।",
        ],
        "en": [
            "Distinguish vectors from scalars.",
            "Find magnitude, direction and components of a vector.",
            "Add, subtract vectors and find the unit vector.",
            "Use the dot product to find angles and perpendicularity.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "ভেক্টরের মৌলিক ধারণা", "en": "Basic Vector Ideas"},
            "points": {
                "bn": [
                    "ভেক্টরের মান ও দিক দুটোই আছে; স্কেলারের শুধু মান।",
                    "উপাংশ রূপ: a = xî + yĵ; মান |a| = √(x² + y²)।",
                    "একক ভেক্টর â = a/|a|, মান 1।",
                    "সমান ভেক্টর: একই মান ও দিক।",
                ],
                "en": [
                    "A vector has magnitude and direction; a scalar has magnitude only.",
                    "Component form: a = xî + yĵ; magnitude |a| = √(x² + y²).",
                    "Unit vector â = a/|a|, magnitude 1.",
                    "Equal vectors: same magnitude and direction.",
                ],
            },
        },
        {
            "title": {"bn": "ভেক্টর প্রক্রিয়া ও ডট গুণফল", "en": "Operations & Dot Product"},
            "points": {
                "bn": [
                    "(a + b) উপাংশভিত্তিক যোগ; ka ভেক্টরকে k গুণ বড়/উল্টো করে।",
                    "ডট গুণফল: a·b = a₁b₁ + a₂b₂ = |a||b|cosθ।",
                    "লম্ব ⟺ a·b = 0; সমান্তরাল ⟺ a = k b।",
                    "cosθ = (a·b)/(|a||b|)।",
                ],
                "en": [
                    "(a + b) adds component-wise; ka scales the vector by k (reverses if k < 0).",
                    "Dot product: a·b = a₁b₁ + a₂b₂ = |a||b|cosθ.",
                    "Perpendicular ⟺ a·b = 0; parallel ⟺ a = k b.",
                    "cosθ = (a·b)/(|a||b|).",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("মান", "|a| = √(x² + y²)"),
            ("একক ভেক্টর", "â = a/|a|"),
            ("ডট গুণফল", "a·b = a₁b₁ + a₂b₂"),
            ("কোণ", "cosθ = (a·b)/(|a||b|)"),
            ("লম্ব", "a·b = 0"),
            ("সমান্তরাল", "a = k b"),
        ],
        "en": [
            ("Magnitude", "|a| = √(x² + y²)"),
            ("Unit vector", "â = a/|a|"),
            ("Dot product", "a·b = a₁b₁ + a₂b₂"),
            ("Angle", "cosθ = (a·b)/(|a||b|)"),
            ("Perpendicular", "a·b = 0"),
            ("Parallel", "a = k b"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "a = 3î + 4ĵ হলে |a| ও একক ভেক্টর নির্ণয় কর।", "en": "If a = 3î + 4ĵ, find |a| and the unit vector."},
            "std": {"bn": {"steps": ["|a| = √(3² + 4²) = √25 = 5।", "â = a/|a| = (3/5)î + (4/5)ĵ।"], "answer": "|a| = 5, â = (3/5)î + (4/5)ĵ"}, "en": {"steps": ["|a| = √(3² + 4²) = √25 = 5.", "â = a/|a| = (3/5)î + (4/5)ĵ."], "answer": "|a| = 5, â = (3/5)î + (4/5)ĵ"}},
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "a = î + 2ĵ, b = 3î − ĵ হলে a·b নির্ণয় কর।", "en": "If a = î + 2ĵ and b = 3î − ĵ, find a·b."},
            "std": {"bn": {"steps": ["a·b = (1)(3) + (2)(−1)।", "= 3 − 2 = 1।"], "answer": "1"}, "en": {"steps": ["a·b = (1)(3) + (2)(−1).", "= 3 − 2 = 1."], "answer": "1"}},
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ১২.১ — প্রশ্ন ২", "en": "Exercise 12.1 — Q2"},
            "statement": {"bn": "a = 2î + 3ĵ, b = 4î − ĵ হলে a·b নির্ণয় কর।", "en": "If a = 2î + 3ĵ and b = 4î − ĵ, find a·b."},
            "std": {"bn": {"steps": ["a·b = (2)(4) + (3)(−1)।", "= 8 − 3 = 5।"], "answer": "5"}, "en": {"steps": ["a·b = (2)(4) + (3)(−1).", "= 8 − 3 = 5."], "answer": "5"}},
        },
        {
            "title": {"bn": "অনুশীলনী ১২.২ — প্রশ্ন ৩", "en": "Exercise 12.2 — Q3"},
            "statement": {"bn": "a = kî + 2ĵ ও b = 3î + 6ĵ পরস্পর লম্ব হলে k-এর মান নির্ণয় কর।", "en": "If a = kî + 2ĵ and b = 3î + 6ĵ are perpendicular, find k."},
            "std": {"bn": {"steps": ["লম্ব ⟹ a·b = 0।", "3k + 12 = 0।", "k = −4।"], "answer": "k = −4"}, "en": {"steps": ["Perpendicular ⟹ a·b = 0.", "3k + 12 = 0.", "k = −4."], "answer": "k = −4"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "|6î + 8ĵ| = কত?", "en": "|6î + 8ĵ| = ?"}, "options": {"bn": ["ক) 10", "খ) 14", "গ) 48", "ঘ) 2"], "en": ["A) 10", "B) 14", "C) 48", "D) 2"]}, "answer": {"bn": "ক) 10", "en": "A) 10"}, "solve": {"bn": ["√(36+64)=10।"], "en": ["√(36+64)=10."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "দুই ভেক্টর লম্ব হলে তাদের ডট গুণফল—", "en": "If two vectors are perpendicular, their dot product is:"}, "options": {"bn": ["ক) 1", "খ) 0", "গ) −1", "ঘ) |a||b|"], "en": ["A) 1", "B) 0", "C) −1", "D) |a||b|"]}, "answer": {"bn": "খ) 0", "en": "B) 0"}, "solve": {"bn": ["cos90° = 0 ⟹ a·b = 0।"], "en": ["cos90° = 0 ⟹ a·b = 0."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "একক ভেক্টরের মান কত?", "en": "Magnitude of a unit vector?"}, "options": {"bn": ["ক) 0", "খ) 1", "গ) 2", "ঘ) অনির্দিষ্ট"], "en": ["A) 0", "B) 1", "C) 2", "D) undefined"]}, "answer": {"bn": "খ) 1", "en": "B) 1"}, "solve": {"bn": ["সংজ্ঞা অনুযায়ী একক ভেক্টরের মান 1।"], "en": ["By definition a unit vector has magnitude 1."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "a = î + 2ĵ, b = 2î − ĵ। (ক) |a| নির্ণয় কর। (খ) a·b নির্ণয় কর। (গ) a ও b-এর মধ্যবর্তী কোণ নির্ণয় কর।", "en": "a = î + 2ĵ, b = 2î − ĵ. (a) Find |a|. (b) Find a·b. (c) Find the angle between a and b."},
            "std": {
                "bn": {"steps": ["(ক) |a| = √5।", "(খ) a·b = (1)(2)+(2)(−1) = 0।", "(গ) a·b = 0 ⟹ θ = 90°, অর্থাৎ লম্ব।"], "answer": "√5; 0; 90°"},
                "en": {"steps": ["(a) |a| = √5.", "(b) a·b = (1)(2)+(2)(−1) = 0.", "(c) a·b = 0 ⟹ θ = 90°, i.e. perpendicular."], "answer": "√5; 0; 90°"},
            },
        },
    ],
    "alerts": {
        "bn": [("উপাংশে:", "î-এর সহগ ও ĵ-এর সহগ আলাদা করে গুণ করো।"), ("চিহ্নে:", "ঋণাত্মক উপাংশের চিহ্ন গুণে রাখো।"), ("কোণে:", "ডট গুণফল শূন্য মানে 90°, স্কেলার 0 নয়।")],
        "en": [("Components:", "Multiply î-coefficients and ĵ-coefficients separately."), ("Signs:", "Track minus signs of negative components."), ("Angle:", "Zero dot product means 90°, not zero scalar.")],
    },
    "revision": {"bn": ["ভেক্টরের মান ও একক ভেক্টর।", "উপাংশভিত্তিক যোগ/বিয়োগ।", "ডট গুণফল a₁b₁+a₂b₂।", "লম্ব ⟺ ডট = 0; কোণ cosθ।"], "en": ["Magnitude and unit vector.", "Component-wise addition/subtraction.", "Dot product a₁b₁+a₂b₂.", "Perpendicular ⟺ dot = 0; angle cosθ."]},
    "stats": {"bn": ["মূল ধারণা: ২ স্লাইড।", "সূত্র: ৬টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 2 slides.", "Formulas: 6.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
