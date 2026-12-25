# -*- coding: utf-8 -*-
"""Chapter diagram registry (images rendered by hm_figs.py into ../diagrams)."""

FIGURES = {
    3: [
        {"title": {"bn": "সমকোণী ত্রিভুজ ও পিথাগোরাসের উপপাদ্য",
                   "en": "Right Triangle and Pythagoras' Theorem"},
         "img": "right_triangle.png",
         "caption": {"bn": "অতিভুজ² = ভূমি² + লম্ব²; ৩-৪-৫ ত্রিভুজে ৯ + ১৬ = ২৫।",
                     "en": "hypotenuse² = base² + height²; for 3-4-5: 9 + 16 = 25."}},
        {"title": {"bn": "ত্রিভুজের বহিঃস্থ কোণ",
                   "en": "Exterior Angle of a Triangle"},
         "img": "exterior_angle.png",
         "caption": {"bn": "বহিঃস্থ কোণ = অন্তঃস্থ বিপরীত দুই কোণের সমষ্টি।",
                     "en": "Exterior angle = sum of the two opposite interior angles."}},
    ],
    4: [
        {"title": {"bn": "৫-৬-৭ ত্রিভুজ ও পরিবৃত্ত অঙ্কন",
                   "en": "Constructing a 5-6-7 Triangle and its Circumcircle"},
         "img": "triangle_construction.png",
         "caption": {"bn": "B থেকে ৫ সেমি ও C থেকে ৬ সেমি চাপ পরস্পরকে A-তে ছেদ করে; O পরিবৃত্তের কেন্দ্র।",
                     "en": "Arcs of 5 cm from B and 6 cm from C meet at A; O is the circumcentre."}},
        {"title": {"bn": "৬০° কোণ অঙ্কন ও সমদ্বিখণ্ডন",
                   "en": "Constructing and Bisecting a 60° Angle"},
         "img": "angle_bisector.png",
         "caption": {"bn": "একই ব্যাসার্ধের চাপ দিয়ে ৬০° কোণকে ৩০° ও ৩০°-এ বিভক্ত করা হয়।",
                     "en": "Equal-radius arcs split the 60° angle into 30° and 30°."}},
    ],
    8: [
        {"title": {"bn": "একক বৃত্তে sin θ ও cos θ",
                   "en": "sin θ and cos θ on the Unit Circle"},
         "img": "unit_circle.png",
         "caption": {"bn": "P(cos θ, sin θ) এবং sin²θ + cos²θ = ১।",
                     "en": "P(cos θ, sin θ) and sin²θ + cos²θ = 1."}},
        {"title": {"bn": "y = sin x-এর লেখচিত্র",
                   "en": "Graph of y = sin x"},
         "img": "sine_graph.png",
         "caption": {"bn": "পরিসর [−১, ১], পর্যায় 2π; প্রতি π/2 পর পর চিহ্ন পরিবর্তন।",
                     "en": "Range [−1, 1], period 2π, with sign change every π/2."}},
    ],
    11: [
        {"title": {"bn": "স্থানাঙ্কে সরলরেখা ও ত্রিভুজ",
                   "en": "Line and Triangle in Coordinates"},
         "img": "coordinate_line.png",
         "caption": {"bn": "A(1,2), B(5,6), C(2,8); AB-এর সমীকরণ y = x + 1, ক্ষেত্রফল ১০ বর্গ একক।",
                     "en": "A(1,2), B(5,6), C(2,8); AB is y = x + 1 and the area is 10 square units."}},
    ],
    13: [
        {"title": {"bn": "ঘনক, সিলিন্ডার, কোণক ও গোলক",
                   "en": "Cube, Cylinder, Cone and Sphere"},
         "img": "solids.png",
         "caption": {"bn": "আয়তন: a³, πr²h, ⅓πr²h, 4/3πr³।",
                     "en": "Volumes: a³, πr²h, ⅓πr²h, 4/3πr³."}},
    ],
}

# Additional diagrams for the remaining chapters.
_MORE = {
    1: [
        {"title": {"bn": "সংযোগ ও ছেদচিহ্নিত ভেন চিত্র",
                   "en": "Venn Diagram of Union and Intersection"},
         "img": "venn_sets.png",
         "caption": {"bn": "n(A∪B) = n(A) + n(B) − n(A∩B) = ৬০ + ৩৫ − ১৫ = ৮০।",
                     "en": "n(A∪B) = n(A) + n(B) − n(A∩B) = 60 + 35 − 15 = 80."}},
        {"title": {"bn": "অন্বয় S: x² + y² = 64, y ≥ 0 — একটি ফাংশন",
                   "en": "Relation S: x² + y² = 64, y ≥ 0 — a function"},
         "img": "relation_semicircle.png",
         "caption": {"bn": "লম্ব-রেখা পরীক্ষা: প্রতিটি x-এর জন্য অর্ধবৃত্তে একটিই বিন্দু; ডোমেন [−৮, ৮], রেঞ্জ [০, ৮]।",
                     "en": "Vertical-line test: one point per x; domain [−8, 8], range [0, 8]."}},
    ],
    2: [
        {"title": {"bn": "(a + b)² অভেদের ক্ষেত্রফল মডেল",
                   "en": "Area Model of (a + b)²"},
         "img": "square_identity.png",
         "caption": {"bn": "বড় বর্গের ক্ষেত্রফল = a² + ab + ab + b² = a² + 2ab + b²।",
                     "en": "Big-square area = a² + ab + ab + b² = a² + 2ab + b²."}},
    ],
    3: [
        {"title": {"bn": "কেন্দ্রস্থ কোণ ও পরিধিস্থ কোণ",
                   "en": "Central Angle and Inscribed Angle"},
         "img": "circle_theorems.png",
         "caption": {"bn": "একই চাপের উপর কেন্দ্রস্থ কোণ পরিধিস্থ কোণের দ্বিগুণ: ∠AOB = ২∠APB।",
                     "en": "On the same arc the central angle is twice the inscribed angle: ∠AOB = 2∠APB."}},
    ],
    5: [
        {"title": {"bn": "y = x² − 5x + 6-এর লেখচিত্র",
                   "en": "Graph of y = x² − 5x + 6"},
         "img": "quadratic_parabola.png",
         "caption": {"bn": "মূল ২ ও ৩, শীর্ষবিন্দু (২.৫, −০.২৫); a > ০ বলে মুখ উপরের দিকে।",
                     "en": "Roots 2 and 3, vertex (2.5, −0.25); opens upward because a > 0."}},
    ],
    6: [
        {"title": {"bn": "অসমতার সমাধান সংখ্যারেখায়",
                   "en": "Inequality Solution on a Number Line"},
         "img": "inequality_line.png",
         "caption": {"bn": "x² − 5x + 6 < 0 ⟹ ২ < x < ৩; ২ ও ৩ খোলা বিন্দু, তাই বর্জিত।",
                     "en": "x² − 5x + 6 < 0 ⟹ 2 < x < 3; 2 and 3 are open, hence excluded."}},
    ],
    7: [
        {"title": {"bn": "অসীম গুণোত্তর ধারার সমাবেশ",
                   "en": "Convergence of an Infinite Geometric Series"},
         "img": "series_convergence.png",
         "caption": {"bn": "আংশিক সমষ্টি ১, ১.৫, ১.৭৫, ১.৮৭৫, … → ২; S∞ = a/(১ − r)।",
                     "en": "Partial sums 1, 1.5, 1.75, 1.875, … → 2; S∞ = a/(1 − r)."}},
    ],
    9: [
        {"title": {"bn": "সূচকীয় ও লগারিদমীয় ফাংশনের লেখ",
                   "en": "Exponential and Logarithmic Graphs"},
         "img": "exp_log_graphs.png",
         "caption": {"bn": "y = ২ˣ ও y = log₂x পরস্পরের বিপরীত; y = x রেখায় প্রতিফলিত।",
                     "en": "y = 2ˣ and y = log₂x are inverses, reflected in y = x."}},
    ],
    10: [
        {"title": {"bn": "প্যাসকেলের ত্রিভুজ",
                   "en": "Pascal's Triangle"},
         "img": "pascal_triangle.png",
         "caption": {"bn": "প্রতিটি সংখ্যা উপরের দুই সংখ্যার সমষ্টি; সহগগুলো C(n, r)।",
                     "en": "Each entry is the sum of the two above it; entries are C(n, r)."}},
    ],
    12: [
        {"title": {"bn": "ভেক্টর যোগের ত্রিভুজ সূত্র",
                   "en": "Triangle Law of Vector Addition"},
         "img": "vector_addition.png",
         "caption": {"bn": "a + b = OB; |৩i + ৪j| = √(৯ + ১৬) = ৫।",
                     "en": "a + b = OB; |3i + 4j| = √(9 + 16) = 5."}},
    ],
    14: [
        {"title": {"bn": "দুইবার মুদ্রা নিক্ষেপের সম্ভাব্যতা বৃক্ষ",
                   "en": "Probability Tree for Two Coin Tosses"},
         "img": "probability_tree.png",
         "caption": {"bn": "চারটি সমসম্ভাব্য ফল HH, HT, TH, TT; প্রতিটির সম্ভাবনা ১/৪।",
                     "en": "Four equally likely outcomes HH, HT, TH, TT, each with probability 1/4."}},
    ],
}
_MORE[15] = [
    {"title": {"bn": "ছয় গণিতবিদের সময়রেখা",
               "en": "Time Line of Six Mathematicians"},
     "img": "math_timeline.png",
     "caption": {"bn": "পিথাগোরাস, ইউক্লিড, আল-খোয়ারিজমি, দেকার্ত, অয়লার ও রামানুজন — অধ্যায়ে প্রত্যেকের অবদান আলোচিত।",
                 "en": "Pythagoras, Euclid, Al-Khwarizmi, Descartes, Euler and Ramanujan — each is discussed in the chapter."}},
]

for _k, _v in _MORE.items():
    FIGURES.setdefault(_k, []).extend(_v)
