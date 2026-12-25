# -*- coding: utf-8 -*-
"""Chapter 8 — Trigonometry (ত্রিকোণমিতি). NCTB 2026, pp. 146-192 (BN) / 158-204 (EN)."""

CHAPTER = {
    "num": 8, "num_bn": "৮", "num_en": "8",
    "title": {"bn": "ত্রিকোণমিতি", "en": "Trigonometry"},
    "pages": {"bn": "১৪৬–১৯২", "en": "158–204"},
    "objectives": {
        "bn": [
            "ডিগ্রি ও রেডিয়ান পরস্পর রূপান্তর করতে পারবে।",
            "চাপের দৈর্ঘ্য ও বৃত্তকলার ক্ষেত্রফল নির্ণয় করতে পারবে।",
            "ত্রিকোণমিতিক অনুপাত, চিহ্ন ও মৌলিক অভেদ প্রয়োগ করতে পারবে।",
            "যৌগিক ও দ্বিগুণ কোণের সূত্র ব্যবহার করে মান নির্ণয় ও অভেদ প্রমাণ করতে পারবে।",
        ],
        "en": [
            "Convert between degrees and radians.",
            "Find arc length and sector area.",
            "Apply trigonometric ratios, signs and basic identities.",
            "Use compound and double-angle formulas to find values and prove identities.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "রেডিয়ান, চাপ ও বৃত্তকলা", "en": "Radians, Arc and Sector"},
            "points": {
                "bn": [
                    "π রেডিয়ান = 180°; 1° = π/180 rad।",
                    "চাপের দৈর্ঘ্য s = rθ (θ রেডিয়ানে)।",
                    "বৃত্তকলার ক্ষেত্রফল = ½ r²θ।",
                ],
                "en": [
                    "π radians = 180°; 1° = π/180 rad.",
                    "Arc length s = rθ (θ in radians).",
                    "Sector area = ½ r²θ.",
                ],
            },
        },
        {
            "title": {"bn": "অনুপাত, চিহ্ন ও মৌলিক অভেদ", "en": "Ratios, Signs and Identities"},
            "points": {
                "bn": [
                    "sinθ = লম্ব/অতিভুজ, cosθ = ভূমি/অতিভুজ, tanθ = লম্ব/ভূমি।",
                    "চতুর্ভাগে চিহ্ন (ASTC): ১ম — সব ধনাত্মক; ২য় — sin; ৩য় — tan; ৪র্থ — cos।",
                    "sin²θ + cos²θ = 1; 1 + tan²θ = sec²θ; 1 + cot²θ = cosec²θ।",
                    "sin(−θ) = −sinθ, cos(−θ) = cosθ, tan(−θ) = −tanθ।",
                ],
                "en": [
                    "sinθ = opposite/hypotenuse, cosθ = adjacent/hypotenuse, tanθ = opposite/adjacent.",
                    "Quadrant signs (ASTC): I all +; II sin; III tan; IV cos.",
                    "sin²θ + cos²θ = 1; 1 + tan²θ = sec²θ; 1 + cot²θ = cosec²θ.",
                    "sin(−θ) = −sinθ, cos(−θ) = cosθ, tan(−θ) = −tanθ.",
                ],
            },
        },
        {
            "title": {"bn": "যৌগিক ও দ্বিগুণ কোণ", "en": "Compound & Double Angle"},
            "points": {
                "bn": [
                    "sin(A ± B) = sinA cosB ± cosA sinB।",
                    "cos(A ± B) = cosA cosB ∓ sinA sinB।",
                    "tan(A ± B) = (tanA ± tanB)/(1 ∓ tanA tanB)।",
                    "sin2A = 2 sinA cosA; cos2A = cos²A − sin²A = 1 − 2sin²A = 2cos²A − 1।",
                ],
                "en": [
                    "sin(A ± B) = sinA cosB ± cosA sinB.",
                    "cos(A ± B) = cosA cosB ∓ sinA sinB.",
                    "tan(A ± B) = (tanA ± tanB)/(1 ∓ tanA tanB).",
                    "sin2A = 2 sinA cosA; cos2A = cos²A − sin²A = 1 − 2sin²A = 2cos²A − 1.",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("রূপান্তর", "π rad = 180°"),
            ("চাপ", "s = rθ"),
            ("বৃত্তকলা", "ক্ষেত্রফল = ½ r²θ"),
            ("মৌলিক অভেদ", "sin²θ + cos²θ = 1"),
            ("যৌগিক", "sin(A+B) = sinA cosB + cosA sinB"),
            ("দ্বিগুণ", "sin2A = 2 sinA cosA"),
            ("cos2A", "cos2A = 1 − 2sin²A"),
            ("sec–tan", "1 + tan²θ = sec²θ"),
        ],
        "en": [
            ("Conversion", "π rad = 180°"),
            ("Arc", "s = rθ"),
            ("Sector", "area = ½ r²θ"),
            ("Basic identity", "sin²θ + cos²θ = 1"),
            ("Compound", "sin(A+B) = sinA cosB + cosA sinB"),
            ("Double angle", "sin2A = 2 sinA cosA"),
            ("cos2A", "cos2A = 1 − 2sin²A"),
            ("sec–tan", "1 + tan²θ = sec²θ"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "যৌগিক কোণের সূত্র ব্যবহার করে sin75°-এর মান নির্ণয় কর।", "en": "Using a compound-angle formula, find sin75°."},
            "given": {"bn": "75° = 45° + 30°", "en": "75° = 45° + 30°"},
            "std": {
                "bn": {"steps": ["sin75° = sin(45° + 30°)।", "= sin45°cos30° + cos45°sin30°।", "= (√2/2)(√3/2) + (√2/2)(1/2)।", "= (√6 + √2)/4।"], "answer": "(√6 + √2)/4"},
                "en": {"steps": ["sin75° = sin(45° + 30°).", "= sin45°cos30° + cos45°sin30°.", "= (√2/2)(√3/2) + (√2/2)(1/2).", "= (√6 + √2)/4."], "answer": "(√6 + √2)/4"},
            },
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "প্রমাণ কর: 1 + tan²θ = sec²θ।", "en": "Prove that 1 + tan²θ = sec²θ."},
            "std": {"bn": {"steps": ["বামপক্ষ = 1 + sin²θ/cos²θ।", "= (cos²θ + sin²θ)/cos²θ।", "= 1/cos²θ = sec²θ = ডানপক্ষ। (প্রমাণিত)"], "answer": "sec²θ"}, "en": {"steps": ["LHS = 1 + sin²θ/cos²θ.", "= (cos²θ + sin²θ)/cos²θ.", "= 1/cos²θ = sec²θ = RHS. (Proved)"], "answer": "sec²θ"}},
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ৮.২ — প্রশ্ন ১", "en": "Exercise 8.2 — Q1"},
            "statement": {"bn": "r = 7 cm, θ = π/3 রেডিয়ান হলে চাপের দৈর্ঘ্য নির্ণয় কর।", "en": "If r = 7 cm and θ = π/3 radians, find the arc length."},
            "std": {"bn": {"steps": ["s = rθ = 7 × π/3।", "= 7π/3 cm।"], "answer": "7π/3 cm"}, "en": {"steps": ["s = rθ = 7 × π/3.", "= 7π/3 cm."], "answer": "7π/3 cm"}},
        },
        {
            "title": {"bn": "অনুশীলনী ৮.৩ — প্রশ্ন ৪", "en": "Exercise 8.3 — Q4"},
            "statement": {"bn": "সমাধান কর (0 ≤ x < 2π): 2sin²x − sinx − 1 = 0।", "en": "Solve (0 ≤ x < 2π): 2sin²x − sinx − 1 = 0."},
            "std": {"bn": {"steps": ["(2sinx + 1)(sinx − 1) = 0।", "sinx = −1/2 ⟹ x = 7π/6, 11π/6।", "sinx = 1 ⟹ x = π/2।"], "answer": "x = π/2, 7π/6, 11π/6"}, "en": {"steps": ["(2sinx + 1)(sinx − 1) = 0.", "sinx = −1/2 ⟹ x = 7π/6, 11π/6.", "sinx = 1 ⟹ x = π/2."], "answer": "x = π/2, 7π/6, 11π/6"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "sin²θ + cos²θ = কত?", "en": "sin²θ + cos²θ = ?"}, "options": {"bn": ["ক) 0", "খ) 1", "গ) 2", "ঘ) tanθ"], "en": ["A) 0", "B) 1", "C) 2", "D) tanθ"]}, "answer": {"bn": "খ) 1", "en": "B) 1"}, "solve": {"bn": ["মৌলিক ত্রিকোণমিতিক অভেদ।"], "en": ["Fundamental trigonometric identity."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "sin30° = কত?", "en": "sin30° = ?"}, "options": {"bn": ["ক) 1", "খ) 1/2", "গ) √3/2", "ঘ) 0"], "en": ["A) 1", "B) 1/2", "C) √3/2", "D) 0"]}, "answer": {"bn": "খ) 1/2", "en": "B) 1/2"}, "solve": {"bn": ["আদর্শ কোণের মান: sin30° = 1/2।"], "en": ["Standard value: sin30° = 1/2."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "π রেডিয়ান = কত ডিগ্রি?", "en": "π radians = how many degrees?"}, "options": {"bn": ["ক) 90°", "খ) 180°", "গ) 270°", "ঘ) 360°"], "en": ["A) 90°", "B) 180°", "C) 270°", "D) 360°"]}, "answer": {"bn": "খ) 180°", "en": "B) 180°"}, "solve": {"bn": ["π rad = 180°।"], "en": ["π rad = 180°."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "(ক) 150°-কে রেডিয়ানে প্রকাশ কর। (খ) cos2A = 1 − 2sin²A প্রমাণ কর। (গ) sin15°-এর মান নির্ণয় কর।", "en": "(a) Express 150° in radians. (b) Prove cos2A = 1 − 2sin²A. (c) Find sin15°."},
            "std": {
                "bn": {"steps": ["(ক) 150° = 150 × π/180 = 5π/6।", "(খ) cos2A = cos²A − sin²A = (1−sin²A) − sin²A = 1 − 2sin²A।", "(গ) sin15° = sin(45°−30°) = (√6 − √2)/4।"], "answer": "5π/6; প্রমাণিত; (√6−√2)/4"},
                "en": {"steps": ["(a) 150° = 150 × π/180 = 5π/6.", "(b) cos2A = cos²A − sin²A = (1−sin²A) − sin²A = 1 − 2sin²A.", "(c) sin15° = sin(45°−30°) = (√6 − √2)/4."], "answer": "5π/6; proved; (√6−√2)/4"},
            },
        },
    ],
    "alerts": {
        "bn": [("মোডে:", "ক্যালকুলেটর degree/radian মোড যাচাই করো।"), ("চিহ্নে:", "কোণ কোন চতুর্ভাগে তা দেখে sin/cos/tan-এর চিহ্ন ঠিক করো।"), ("অভেদে:", "শুধু এক পক্ষ পরিবর্তন করে অন্যপক্ষে পৌঁছাও, দুই পক্ষ একসাথে বদলাবে না।")],
        "en": [("Mode:", "Check your calculator is in degree or radian mode."), ("Signs:", "Identify the quadrant to fix the sign of sin/cos/tan."), ("Identities:", "Work on one side only until it equals the other.")],
    },
    "revision": {"bn": ["π rad = 180°; s = rθ; ক্ষেত্রফল = ½r²θ।", "ASTC চিহ্ন; মৌলিক অভেদ তিনটি।", "যৌগিক ও দ্বিগুণ কোণের সূত্র।", "সমীকরণ: sin/cos-এর মান → কোণ।"], "en": ["π rad = 180°; s = rθ; area = ½r²θ.", "ASTC signs; three basic identities.", "Compound and double-angle formulas.", "Equations: value of sin/cos → angle."]},
    "stats": {"bn": ["মূল ধারণা: ৩ স্লাইড।", "সূত্র: ৮টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 3 slides.", "Formulas: 8.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
