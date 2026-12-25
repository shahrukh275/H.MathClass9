# -*- coding: utf-8 -*-
"""Chapter 4 — Geometric Constructions (জ্যামিতিক অঙ্কন). NCTB 2026, pp. 82-95 (BN) / 90-103 (EN)."""

CHAPTER = {
    "num": 4, "num_bn": "৪", "num_en": "4",
    "title": {"bn": "জ্যামিতিক অঙ্কন", "en": "Geometric Constructions"},
    "pages": {"bn": "৮২–৯৫", "en": "90–103"},
    "objectives": {
        "bn": [
            "রুলার ও কম্পাসের সাহায্যে মৌলিক অঙ্কন সম্পন্ন করতে পারবে।",
            "বাহু/কোণ দেওয়া থাকলে ত্রিভুজ অঙ্কন করতে পারবে।",
            "সদৃশ ত্রিভুজ ও প্রদত্ত অনুপাতে রেখাংশ বিভক্ত করতে পারবে।",
            "পরিবৃত্ত ও অন্তর্বৃত্ত অঙ্কন ও কেন্দ্র ব্যাখ্যা করতে পারবে।",
        ],
        "en": [
            "Complete basic constructions with ruler and compass.",
            "Construct a triangle from given sides/angles.",
            "Construct similar triangles and divide a segment in a given ratio.",
            "Construct the circumcircle and incircle and explain their centres.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "মৌলিক অঙ্কন", "en": "Basic Constructions"},
            "points": {
                "bn": [
                    "রেখাংশের লম্ব সমদ্বিখণ্ডক: দুই প্রান্ত থেকে সমান ব্যাসার্ধের বৃত্তচাপ।",
                    "কোণের সমদ্বিখণ্ডক: শীর্ষবিন্দু থেকে সমান ব্যাসার্ধের চাপ, তারপর চাপ দুটির ছেদ।",
                    "60° কোণ: সমবাহু ত্রিভুজের ধারণা ব্যবহার করে।",
                    "প্রতিটি অঙ্কনে করণ (construction lines) হালকা ও চূড়ান্ত রেখা গাঢ় রাখো।",
                ],
                "en": [
                    "Perpendicular bisector: equal arcs from both endpoints.",
                    "Angle bisector: equal arcs from the vertex, then bisect the arc span.",
                    "60° angle: use the idea of an equilateral triangle.",
                    "Keep construction lines light and final lines bold in every figure.",
                ],
            },
        },
        {
            "title": {"bn": "ত্রিভুজ ও বৃত্তের অঙ্কন", "en": "Triangles & Circles"},
            "points": {
                "bn": [
                    "দুই বাহু ও অন্তর্ভুক্ত কোণ, অথবা তিন বাহু জানা থাকলে ত্রিভুজ অঙ্কন সম্ভব।",
                    "সদৃশ ত্রিভুজ: প্রদত্ত ত্রিভুজের বাহুগুলোর সমানুপাতিক বাহু নিয়ে অঙ্কন।",
                    "পরিবৃত্ত: বাহুর লম্ব সমদ্বিখণ্ডকগুলোর ছেদবিন্দু = পরিকেন্দ্র।",
                    "অন্তর্বৃত্ত: কোণের সমদ্বিখণ্ডকগুলোর ছেদবিন্দু = অন্তঃকেন্দ্র।",
                ],
                "en": [
                    "A triangle is constructible from two sides and the included angle, or from three sides.",
                    "Similar triangle: construct with sides proportional to the given triangle.",
                    "Circumcircle: intersection of perpendicular bisectors = circumcentre.",
                    "Incircle: intersection of angle bisectors = incentre.",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("পরিকেন্দ্র", "বাহুর লম্ব সমদ্বিখণ্ডকগুলোর ছেদবিন্দু"),
            ("অন্তঃকেন্দ্র", "কোণের সমদ্বিখণ্ডকগুলোর ছেদবিন্দু"),
            ("সদৃশ অনুপাত", "নতুন বাহু = (অনুপাত) × মূল বাহু"),
            ("রেখাংশ বিভাজন", "m : n অনুপাতে অন্তঃবিভাজন বিন্দু"),
            ("60° কোণ", "সমবাহু ত্রিভুজের শীর্ষ কোণ"),
        ],
        "en": [
            ("Circumcentre", "intersection of perpendicular bisectors"),
            ("Incentre", "intersection of angle bisectors"),
            ("Similar ratio", "new side = (ratio) × original side"),
            ("Segment division", "internal point dividing in ratio m : n"),
            ("60° angle", "vertex angle of an equilateral triangle"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "5 cm, 6 cm ও 7 cm বাহুবিশিষ্ট একটি ত্রিভুজ অঙ্কন কর।", "en": "Construct a triangle with sides 5 cm, 6 cm and 7 cm."},
            "std": {
                "bn": {"steps": ["BC = 7 cm আঁকি।", "B থেকে 5 cm ও C থেকে 6 cm ব্যাসার্ধে দুটি চাপ আঁকি; ছেদবিন্দু A।", "AB ও AC যোগ করি ⟹ △ABC-ই উদ্দিষ্ট ত্রিভুজ।", "যুক্তি: বাহু তিনটি প্রদত্ত দৈর্ঘ্য ধারণ করে।"], "answer": "△ABC অঙ্কিত"},
                "en": {"steps": ["Draw BC = 7 cm.", "From B draw an arc of 5 cm and from C an arc of 6 cm; intersection A.", "Join AB, AC ⟹ △ABC is the required triangle.", "Justification: the three sides have the given lengths."], "answer": "△ABC constructed"},
            },
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "একটি ত্রিভুজের পরিবৃত্ত অঙ্কনের ধাপ বর্ণনা কর।", "en": "Describe the steps to construct the circumcircle of a triangle."},
            "std": {
                "bn": {"steps": ["△ABC আঁকি।", "AB ও BC-এর লম্ব সমদ্বিখণ্ডক আঁকি; ছেদবিন্দু O।", "O-কে কেন্দ্র, OA ব্যাসার্ধ নিয়ে বৃত্ত আঁকি।", "এই বৃত্তই পরিবৃত্ত; O = পরিকেন্দ্র।"], "answer": "পরিবৃত্ত অঙ্কিত"},
                "en": {"steps": ["Draw △ABC.", "Draw perpendicular bisectors of AB and BC; intersection O.", "With centre O and radius OA draw the circle.", "This is the circumcircle; O = circumcentre."], "answer": "Circumcircle constructed"},
            },
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ৪.১ — প্রশ্ন ১", "en": "Exercise 4.1 — Q1"},
            "statement": {"bn": "60° কোণ অঙ্কন করে তাকে সমদ্বিখণ্ডিত করে 30° কোণ তৈরি কর।", "en": "Construct a 60° angle and bisect it to obtain 30°."},
            "std": {"bn": {"steps": ["রশ্মি BX আঁকি; B-কে কেন্দ্র সমান ব্যাসার্ধে চাপ।", "একই ব্যাসার্ধে চাপ কেটে 60° বিন্দু A পাওয়া যায় ⟹ ∠ABX = 60°।", "∠ABX-এর সমদ্বিখণ্ডক আঁকি ⟹ 30°।"], "answer": "30° কোণ"}, "en": {"steps": ["Draw ray BX; arc from centre B.", "With same radius mark A giving ∠ABX = 60°.", "Bisect ∠ABX ⟹ 30°."], "answer": "30° angle"}},
        },
        {
            "title": {"bn": "অনুশীলনী ৪.২ — প্রশ্ন ৩", "en": "Exercise 4.2 — Q3"},
            "statement": {"bn": "△ABC-এর সদৃশ একটি ত্রিভুজ অঙ্কন কর যার বাহুগুলো মূল ত্রিভুজের 3/2 গুণ।", "en": "Construct a triangle similar to △ABC whose sides are 3/2 times those of △ABC."},
            "std": {"bn": {"steps": ["△ABC আঁকি।", "একটি রশ্মিতে সমান 2 অংশ কেটে তৃতীয় বিন্দু পর্যন্ত বর্ধিত করি (3/2 অনুপাত)।", "সদৃশতার শর্ত মেনে সমান্তরাল রেখা টেনে নতুন ত্রিভুজ আঁকি।"], "answer": "সদৃশ ত্রিভুজ (3/2 অনুপাত)"}, "en": {"steps": ["Draw △ABC.", "On a ray mark 2 equal parts and extend to a 3rd point (ratio 3/2).", "Draw parallels to build the similar triangle."], "answer": "Similar triangle (ratio 3/2)"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "পরিবৃত্তের কেন্দ্র কোনটির ছেদবিন্দু?", "en": "The circumcentre is the intersection of:"}, "options": {"bn": ["ক) মধ্যমা", "খ) লম্ব সমদ্বিখণ্ডক", "গ) কোণ সমদ্বিখণ্ডক", "ঘ) উচ্চতা"], "en": ["A) medians", "B) perpendicular bisectors", "C) angle bisectors", "D) altitudes"]}, "answer": {"bn": "খ) লম্ব সমদ্বিখণ্ডক", "en": "B) perpendicular bisectors"}, "solve": {"bn": ["পরিকেন্দ্র = বাহুর লম্ব সমদ্বিখণ্ডকের ছেদ।"], "en": ["Circumcentre = intersection of perpendicular bisectors."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "অন্তঃকেন্দ্র কোনটির ছেদবিন্দু?", "en": "The incentre is the intersection of:"}, "options": {"bn": ["ক) কোণ সমদ্বিখণ্ডক", "খ) লম্ব সমদ্বিখণ্ডক", "গ) মধ্যমা", "ঘ) বাহু"], "en": ["A) angle bisectors", "B) perpendicular bisectors", "C) medians", "D) sides"]}, "answer": {"bn": "ক) কোণ সমদ্বিখণ্ডক", "en": "A) angle bisectors"}, "solve": {"bn": ["অন্তঃকেন্দ্র = কোণ সমদ্বিখণ্ডকের ছেদ।"], "en": ["Incentre = intersection of angle bisectors."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "60° কোণ কোন ত্রিভুজের শীর্ষকোণ?", "en": "60° is the vertex angle of which triangle?"}, "options": {"bn": ["ক) সমকোণী", "খ) সমবাহু", "গ) সমদ্বিবাহু", "ঘ) বিষমবাহু"], "en": ["A) right", "B) equilateral", "C) isosceles", "D) scalene"]}, "answer": {"bn": "খ) সমবাহু", "en": "B) equilateral"}, "solve": {"bn": ["সমবাহু ত্রিভুজের প্রতিটি কোণ 60°।"], "en": ["Every angle of an equilateral triangle is 60°."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "4 cm, 5 cm, 6 cm বাহুবিশিষ্ট ত্রিভুজ অঙ্কন করে তার পরিবৃত্ত আঁক। (ক) ত্রিভুজ অঙ্কনের ধাপ লেখ। (খ) পরিবৃত্তের কেন্দ্র কীভাবে পাবে? (গ) কেন্দ্রটি ত্রিভুজের ভেতরে না বাইরে ব্যাখ্যা কর।", "en": "Construct a triangle with sides 4, 5, 6 cm and draw its circumcircle. (a) Write the triangle steps. (b) How is the centre found? (c) Explain whether the centre lies inside or outside."},
            "std": {
                "bn": {"steps": ["(ক) BC = 6 cm; B থেকে 4 cm, C থেকে 5 cm চাপ ⟹ A; যোগ করি।", "(খ) AB ও AC-এর লম্ব সমদ্বিখণ্ডকের ছেদ = O।", "(গ) ত্রিভুজটি সূক্ষ্মকোণী, তাই পরিকেন্দ্র ভেতরে অবস্থান করে।"], "answer": "পরিবৃত্ত অঙ্কিত; কেন্দ্র ভেতরে"},
                "en": {"steps": ["(a) BC = 6 cm; arcs 4 cm from B and 5 cm from C meet at A; join.", "(b) Intersection of perpendicular bisectors of AB and AC = O.", "(c) The triangle is acute, so the circumcentre lies inside."], "answer": "Circumcircle drawn; centre inside"},
            },
        },
    ],
    "alerts": {
        "bn": [("কম্পাসে:", "চাপ আঁকার সময় ব্যাসার্ধ পরিবর্তন করো না।"), ("লেবেলে:", "প্রতিটি বিন্দু ও কোণ স্পষ্টভাবে নাম দাও।"), ("যুক্তিতে:", "অঙ্কনের পরে সংক্ষেপে যুক্তি (justification) লেখো।")],
        "en": [("Compass:", "Do not change the radius while drawing an arc set."), ("Labels:", "Name every point and angle clearly."), ("Justification:", "Write a short justification after constructing.")],
    },
    "revision": {
        "bn": ["লম্ব সমদ্বিখণ্ডক ও কোণ সমদ্বিখণ্ডকের মৌলিক অঙ্কন।", "দুই বাহু+অন্তর্ভুক্ত কোণ বা তিন বাহু থেকে ত্রিভুজ।", "পরিকেন্দ্র = লম্ব সমদ্বিখণ্ডক, অন্তঃকেন্দ্র = কোণ সমদ্বিখণ্ডক।", "সদৃশ ত্রিভুজ = সমানুপাতিক বাহু।"],
        "en": ["Basic constructions of perpendicular and angle bisectors.", "Triangle from two sides + included angle, or three sides.", "Circumcentre = perpendicular bisectors; incentre = angle bisectors.", "Similar triangle = proportional sides."],
    },
    "stats": {"bn": ["মূল ধারণা: ২ স্লাইড।", "মূল অঙ্কন: ৫টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 2 slides.", "Key constructions: 5.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
