# -*- coding: utf-8 -*-
"""Chapter 13 — Solid Geometry (ঘন জ্যামিতি). NCTB 2026, pp. 287-305 (BN) / 305-325 (EN)."""

CHAPTER = {
    "num": 13, "num_bn": "১৩", "num_en": "13",
    "title": {"bn": "ঘন জ্যামিতি", "en": "Solid Geometry"},
    "pages": {"bn": "২৮৭–৩০৫", "en": "305–325"},
    "objectives": {
        "bn": [
            "ঘনবস্তুর (কিউব, কিউবয়েড, সিলিন্ডার, কোণ, গোলক) ধারণা বুঝতে পারবে।",
            "তলের ক্ষেত্রফল ও আয়তন নির্ণয় করতে পারবে।",
            "অয়লারের সূত্র F + V − E = 2 যাচাই করতে পারবে।",
            "ফ্রাস্টামসহ বাস্তব সমস্যা সমাধান করতে পারবে।",
        ],
        "en": [
            "Understand solids (cube, cuboid, cylinder, cone, sphere).",
            "Find surface area and volume.",
            "Verify Euler's formula F + V − E = 2.",
            "Solve real problems including frustums.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "ঘনবস্তু ও অয়লারের সূত্র", "en": "Solids & Euler's Formula"},
            "points": {
                "bn": [
                    "মুখ (F), শীর্ষ (V), ধার (E) — বহুতলকে F + V − E = 2।",
                    "কিউব: 6 মুখ, 8 শীর্ষ, 12 ধার ⟹ 6+8−12 = 2।",
                    "কিউবয়েডের আয়তন = দৈর্ঘ্য × প্রস্থ × উচ্চতা।",
                ],
                "en": [
                    "Faces (F), vertices (V), edges (E) — for polyhedra F + V − E = 2.",
                    "Cube: 6 faces, 8 vertices, 12 edges ⟹ 6+8−12 = 2.",
                    "Cuboid volume = length × breadth × height.",
                ],
            },
        },
        {
            "title": {"bn": "তলের ক্ষেত্রফল ও আয়তন", "en": "Surface Area & Volume"},
            "points": {
                "bn": [
                    "কিউব: V = a³, সমগ্রতল = 6a²।",
                    "সিলিন্ডার: V = πr²h, বক্রতল = 2πrh, সমগ্রতল = 2πr(r+h)।",
                    "কোণ: V = ⅓πr²h, বক্রতল = πrl (l = √(r²+h²))।",
                    "গোলক: V = 4/3 πr³, তল = 4πr²।",
                ],
                "en": [
                    "Cube: V = a³, total surface = 6a².",
                    "Cylinder: V = πr²h, curved = 2πrh, total = 2πr(r+h).",
                    "Cone: V = ⅓πr²h, curved = πrl (l = √(r²+h²)).",
                    "Sphere: V = 4/3 πr³, surface = 4πr².",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("কিউব", "V = a³, তল = 6a²"),
            ("কিউবয়েড", "V = lbh, তল = 2(lb+bh+hl)"),
            ("সিলিন্ডার", "V = πr²h, সমগ্রতল = 2πr(r+h)"),
            ("কোণ", "V = ⅓πr²h, বক্রতল = πrl"),
            ("গোলক", "V = 4/3πr³, তল = 4πr²"),
            ("অয়লার", "F + V − E = 2"),
            ("কোণের নতি-উচ্চতা", "l = √(r² + h²)"),
        ],
        "en": [
            ("Cube", "V = a³, surface = 6a²"),
            ("Cuboid", "V = lbh, surface = 2(lb+bh+hl)"),
            ("Cylinder", "V = πr²h, total = 2πr(r+h)"),
            ("Cone", "V = ⅓πr²h, curved = πrl"),
            ("Sphere", "V = 4/3πr³, surface = 4πr²"),
            ("Euler", "F + V − E = 2"),
            ("Cone slant", "l = √(r² + h²)"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "একটি কিউবের বাহু 4 cm হলে আয়তন ও সমগ্রতলের ক্ষেত্রফল নির্ণয় কর।", "en": "A cube has side 4 cm. Find its volume and total surface area."},
            "std": {"bn": {"steps": ["V = a³ = 4³ = 64 ঘন সেমি।", "তল = 6a² = 6 × 16 = 96 বর্গ সেমি।"], "answer": "V = 64 ঘন সেমি, তল = 96 বর্গ সেমি"}, "en": {"steps": ["V = a³ = 4³ = 64 cm³.", "Surface = 6a² = 6 × 16 = 96 cm²."], "answer": "V = 64 cm³, surface = 96 cm²"}},
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "একটি কোণের ব্যাসার্ধ 3 cm ও উচ্চতা 4 cm হলে আয়তন ও বক্রতল নির্ণয় কর।", "en": "A cone has radius 3 cm and height 4 cm. Find its volume and curved surface area."},
            "std": {"bn": {"steps": ["l = √(3² + 4²) = 5 cm।", "V = ⅓πr²h = ⅓π(9)(4) = 12π ঘন সেমি।", "বক্রতল = πrl = π(3)(5) = 15π বর্গ সেমি।"], "answer": "V = 12π ঘন সেমি, বক্রতল = 15π বর্গ সেমি"}, "en": {"steps": ["l = √(3² + 4²) = 5 cm.", "V = ⅓πr²h = ⅓π(9)(4) = 12π cm³.", "Curved surface = πrl = π(3)(5) = 15π cm²."], "answer": "V = 12π cm³, curved = 15π cm²"}},
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ১৩.১ — প্রশ্ন ৩", "en": "Exercise 13.1 — Q3"},
            "statement": {"bn": "7 cm ব্যাসার্ধের একটি গোলকের আয়তন ও সমগ্রতল নির্ণয় কর।", "en": "Find the volume and surface area of a sphere of radius 7 cm."},
            "std": {"bn": {"steps": ["V = 4/3 πr³ = 4/3 π(343) = 1372π/3 ঘন সেমি।", "তল = 4πr² = 4π(49) = 196π বর্গ সেমি।"], "answer": "V = 1372π/3, তল = 196π"}, "en": {"steps": ["V = 4/3 πr³ = 4/3 π(343) = 1372π/3 cm³.", "Surface = 4πr² = 4π(49) = 196π cm²."], "answer": "V = 1372π/3, surface = 196π"}},
        },
        {
            "title": {"bn": "অনুশীলনী ১৩.২ — প্রশ্ন ২", "en": "Exercise 13.2 — Q2"},
            "statement": {"bn": "একটি সিলিন্ডারের ব্যাসার্ধ 5 cm ও উচ্চতা 10 cm হলে আয়তন নির্ণয় কর।", "en": "A cylinder has radius 5 cm and height 10 cm. Find its volume."},
            "std": {"bn": {"steps": ["V = πr²h = π(25)(10)।", "= 250π ঘন সেমি।"], "answer": "250π ঘন সেমি"}, "en": {"steps": ["V = πr²h = π(25)(10).", "= 250π cm³."], "answer": "250π cm³"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "অয়লারের সূত্র কোনটি?", "en": "Which is Euler's formula?"}, "options": {"bn": ["ক) F+V+E=2", "খ) F+V−E=2", "গ) F−V−E=2", "ঘ) F+V−E=0"], "en": ["A) F+V+E=2", "B) F+V−E=2", "C) F−V−E=2", "D) F+V−E=0"]}, "answer": {"bn": "খ) F+V−E=2", "en": "B) F+V−E=2"}, "solve": {"bn": ["বহুতলের জন্য F+V−E=2।"], "en": ["For polyhedra F+V−E=2."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "বাহু a হলে কিউবের সমগ্রতল—", "en": "Surface area of a cube of side a is:"}, "options": {"bn": ["ক) a²", "খ) 4a²", "গ) 6a²", "ঘ) a³"], "en": ["A) a²", "B) 4a²", "C) 6a²", "D) a³"]}, "answer": {"bn": "গ) 6a²", "en": "C) 6a²"}, "solve": {"bn": ["6টি সমান বর্গমুখ: 6a²।"], "en": ["6 equal square faces: 6a²."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "গোলকের আয়তনের সূত্র—", "en": "Volume of a sphere is:"}, "options": {"bn": ["ক) 4πr²", "খ) 4/3πr³", "গ) ⅓πr²h", "ঘ) πr²h"], "en": ["A) 4πr²", "B) 4/3πr³", "C) ⅓πr²h", "D) πr²h"]}, "answer": {"bn": "খ) 4/3πr³", "en": "B) 4/3πr³"}, "solve": {"bn": ["গোলকের আয়তন 4/3πr³।"], "en": ["Sphere volume is 4/3πr³."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "একটি সিলিন্ডারের ব্যাসার্ধ 7 cm, উচ্চতা 10 cm। (ক) আয়তন নির্ণয় কর। (খ) সমগ্রতল নির্ণয় কর। (গ) একই ব্যাসার্ধ-উচ্চতার কোণের আয়তনের সাথে তুলনা কর।", "en": "A cylinder has radius 7 cm and height 10 cm. (a) Find its volume. (b) Find its total surface. (c) Compare with the volume of a cone of the same radius and height."},
            "std": {
                "bn": {"steps": ["(ক) V = π(49)(10) = 490π ঘন সেমি।", "(খ) সমগ্রতল = 2πr(r+h) = 2π(7)(17) = 238π বর্গ সেমি।", "(গ) কোণের আয়তন = ⅓ × সিলিন্ডারের আয়তন = 490π/3; সুতরাং কোণ সিলিন্ডারের এক-তৃতীয়াংশ।"], "answer": "490π; 238π; কোণ = ⅓"},
                "en": {"steps": ["(a) V = π(49)(10) = 490π cm³.", "(b) Total surface = 2πr(r+h) = 2π(7)(17) = 238π cm².", "(c) Cone volume = ⅓ × cylinder = 490π/3; i.e. one-third of the cylinder."], "answer": "490π; 238π; cone = ⅓"},
            },
        },
    ],
    "alerts": {
        "bn": [("এককে:", "সব মাপ একই এককে নাও (cm ↔ m রূপান্তর)।"), ("সূত্রে:", "কোণের আয়তনে ⅓ নিতে ভুলো না; গোলকে 4/3।"), ("পৃষ্ঠতলে:", "সমগ্রতল = বক্রতল + দুই ভূমির ক্ষেত্রফল (সিলিন্ডারে)।")],
        "en": [("Units:", "Use one unit throughout (convert cm ↔ m)."), ("Formulas:", "Remember ⅓ for a cone and 4/3 for a sphere."), ("Surface:", "Total surface = curved + two bases (for a cylinder).")],
    },
    "revision": {"bn": ["কিউব a³, 6a²; কিউবয়েড lbh।", "সিলিন্ডার πr²h, 2πr(r+h)।", "কোণ ⅓πr²h, πrl; গোলক 4/3πr³, 4πr²।", "অয়লার F+V−E=2।"], "en": ["Cube a³, 6a²; cuboid lbh.", "Cylinder πr²h, 2πr(r+h).", "Cone ⅓πr²h, πrl; sphere 4/3πr³, 4πr².", "Euler F+V−E=2."]},
    "stats": {"bn": ["মূল ধারণা: ২ স্লাইড।", "সূত্র: ৭টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 2 slides.", "Formulas: 7.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
