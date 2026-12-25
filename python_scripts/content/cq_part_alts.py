# -*- coding: utf-8 -*-
"""Alternative methods for selected board CQ sub-questions.

Keyed by (chapter, position of the CQ in that chapter, part label).  The build
gives each entry its own hidden, animated solution slide behind an
"(ক) বিকল্প সমাধান" button, leaving the conventional solution as the default.

Only parts with a genuinely different route are listed: a counterexample instead
of a range computation, undetermined coefficients instead of cover-up, logs
instead of equal bases, combinations instead of successive conditional
probabilities, and so on.
"""


def _v(steps_bn, steps_en, ans_bn, ans_en):
    return {"bn": {"steps": steps_bn, "answer": ans_bn},
            "en": {"steps": steps_en, "answer": ans_en}}


PART_ALT = {
    # Ch1 খ — surjectivity, disproved by one counterexample instead of solving for x
    (1, 0, "খ"): _v(
        ["কোডোমেইন R; অন-টু নয় দেখাতে একটিমাত্র কোডোমেইন উপাদান দেখালেই যথেষ্ট।",
         "y = 0 ∈ R নিই; 1/√(3x − 2) = 0 কোনো x-এর জন্যই সম্ভব নয়, কারণ ভগ্নাংশ কখনো শূন্য হয় না।",
         "∴ কোনো x নেই যার প্রতিবিম্ব 0 ⟹ f অন-টু (সার্জেক্টিভ) নয়।"],
        ["The codomain is R; to disprove surjectivity a single codomain value is enough.",
         "Take y = 0 ∈ R; 1/√(3x − 2) = 0 has no solution because a fraction is never zero.",
         "∴ no x maps to 0 ⟹ f is not onto (not surjective)."],
        "Not onto; range (0, ∞) ≠ R", "Not onto; range (0, ∞) ≠ R"),

    # Ch2 গ — undetermined coefficients instead of polynomial division + cover-up
    (2, 0, "গ"): _v(
        ["ধরি P(x) = 3 + A/(x − 2) + B/(x − 3) + C/(x − 4)।",
         "উভয় পক্ষকে (x − 2)(x − 3)(x − 4) দিয়ে গুণ: 3x³ = 3(x³ − 9x² + 26x − 24) + A(x − 3)(x − 4) + B(x − 2)(x − 4) + C(x − 2)(x − 3)।",
         "x²-এর সহগ: −27 + A + B + C = 0 ⟹ B + 2C = 111 (হিসাব করে)।",
         "x ও ধ্রুবক তুলনা: 2B + 3C = 126 ⟹ C = 96, B = −81, A = 12।",
         "∴ P(x) = 3 + 12/(x − 2) − 81/(x − 3) + 96/(x − 4)।"],
        ["Write P(x) = 3 + A/(x − 2) + B/(x − 3) + C/(x − 4).",
         "Multiply by (x − 2)(x − 3)(x − 4): 3x³ = 3(x³ − 9x² + 26x − 24) + A(x − 3)(x − 4) + B(x − 2)(x − 4) + C(x − 2)(x − 3).",
         "Comparing x²: −27 + A + B + C = 0, giving B + 2C = 111 after simplifying.",
         "Comparing x and the constant: 2B + 3C = 126 ⟹ C = 96, B = −81, A = 12.",
         "∴ P(x) = 3 + 12/(x − 2) − 81/(x − 3) + 96/(x − 4)."],
        "3 + 12/(x − 2) − 81/(x − 3) + 96/(x − 4)",
        "3 + 12/(x − 2) − 81/(x − 3) + 96/(x − 4)"),

    # Ch5 ক — completing the square instead of the discriminant rule
    (5, 0, "ক"): _v(
        ["পূর্ণ বর্গে: x² − 5x + 2 = (x − 5/2)² − 25/4 + 2 = (x − 5/2)² − 17/4।",
         "সমীকরণ = 0 ⟹ (x − 5/2)² = 17/4 > 0।",
         "বর্গ অঋণাত্মক এবং ডানপক্ষ ধনাত্মক ⟹ দুইটি ভিন্ন বাস্তব মূল, x = (5 ± √17)/2।",
         "√17 অমূলদ ⟹ মূল দুইটি অমূলদ; নিশ্চায়ক D = 4 × 17/4 = 17।"],
        ["Complete the square: x² − 5x + 2 = (x − 5/2)² − 25/4 + 2 = (x − 5/2)² − 17/4.",
         "Setting it to zero: (x − 5/2)² = 17/4 > 0.",
         "A square is non-negative and the right side is positive ⟹ two distinct real roots, x = (5 ± √17)/2.",
         "√17 is irrational ⟹ both roots are irrational; the discriminant is D = 17."],
        "D = 17 > 0, two distinct irrational roots",
        "D = 17 > 0, two distinct irrational roots"),

    # Ch7 ক — split off the whole part instead of shifting by 100
    (7, 0, "ক"): _v(
        ["2.3131… = 2 + 0.3131…।",
         "দুই অঙ্ক পুনরাবৃত্তির নিয়মে 0.3131… = 31/99।",
         "∴ 2.3131… = 2 + 31/99 = (198 + 31)/99 = 229/99।"],
        ["2.3131… = 2 + 0.3131….",
         "Two repeating digits: 0.3131… = 31/99.",
         "∴ 2.3131… = 2 + 31/99 = (198 + 31)/99 = 229/99."],
        "229/99", "229/99"),

    # Ch9 ক — take logarithms instead of matching bases
    (9, 0, "ক"): _v(
        ["উভয় পক্ষে log₅ নিই: log₅(5 · 125ˣ) = log₅(25^(x+4))।",
         "1 + 3x = 2(x + 4) = 2x + 8।",
         "∴ x = 7।"],
        ["Take log₅ of both sides: log₅(5 · 125ˣ) = log₅(25^(x+4)).",
         "1 + 3x = 2(x + 4) = 2x + 8.",
         "∴ x = 7."],
        "x = 7", "x = 7"),

    # Ch10 ক — repeated squaring instead of Pascal's triangle
    (10, 0, "ক"): _v(
        ["(2 + x/5)² = 4 + 4x/5 + x²/25।",
         "আবার বর্গ: (4 + 4x/5 + x²/25)²।",
         "= 16 + (32/5)x + (16/25 + 8/25)x² + (8/125)x³ + x⁴/625।",
         "= 16 + 32x/5 + 24x²/25 + 8x³/125 + x⁴/625 (Pascal-এর উত্তরের সাথে মিলে যায়)।"],
        ["(2 + x/5)² = 4 + 4x/5 + x²/25.",
         "Square again: (4 + 4x/5 + x²/25)².",
         "= 16 + (32/5)x + (16/25 + 8/25)x² + (8/125)x³ + x⁴/625.",
         "= 16 + 32x/5 + 24x²/25 + 8x³/125 + x⁴/625 (matches the Pascal result)."],
        "16 + 32x/5 + 24x²/25 + 8x³/125 + x⁴/625",
        "16 + 32x/5 + 24x²/25 + 8x³/125 + x⁴/625"),

    # Ch11 ক — two-point form instead of point-slope
    (11, 0, "ক"): _v(
        ["দুই বিন্দুর রূপ: (y − 4)/(x + 3) = (−5 − 4)/(5 + 3) = −9/8।",
         "8(y − 4) = −9(x + 3) ⟹ 8y − 32 = −9x − 27।",
         "∴ 9x + 8y − 5 = 0।"],
        ["Two-point form: (y − 4)/(x + 3) = (−5 − 4)/(5 + 3) = −9/8.",
         "8(y − 4) = −9(x + 3) ⟹ 8y − 32 = −9x − 27.",
         "∴ 9x + 8y − 5 = 0."],
        "9x + 8y − 5 = 0", "9x + 8y − 5 = 0"),

    # Ch11 খ — compare slopes instead of vector components
    (11, 0, "খ"): _v(
        ["AB-এর ঢাল = (4 − 4)/(6 + 3) = 0; DC-এর ঢাল = (−5 + 5)/(5 + 4) = 0 ⟹ AB ∥ DC।",
         "AD-এর ঢাল = (−5 − 4)/(−4 + 3) = 9; BC-এর ঢাল = (−5 − 4)/(5 − 6) = 9 ⟹ AD ∥ BC।",
         "উভয় জোড়া বিপরীত বাহু সমান্তরাল ⟹ ABCD সামান্তরিক।",
         "সন্নিহিত বাহুর ঢালের গুণফল 0 × 9 = 0 ≠ −1 ⟹ সমকোণ নেই ⟹ আয়তক্ষেত্র নয়।"],
        ["Slope AB = (4 − 4)/(6 + 3) = 0; slope DC = (−5 + 5)/(5 + 4) = 0 ⟹ AB ∥ DC.",
         "Slope AD = (−5 − 4)/(−4 + 3) = 9; slope BC = (−5 − 4)/(5 − 6) = 9 ⟹ AD ∥ BC.",
         "Both pairs of opposite sides are parallel ⟹ ABCD is a parallelogram.",
         "Product of adjacent slopes 0 × 9 = 0 ≠ −1 ⟹ no right angle ⟹ not a rectangle."],
        "Parallelogram", "Parallelogram"),

    # Ch12 ক — S = πd² shortcut
    (12, 0, "ক"): _v(
        ["d = 6 ⟹ r = 3।",
         "S = 4πr² = 4π(9) = 36π বর্গ সে.মি.।",
         "সংক্ষিপ্ত সূত্র S = πd² = π(6²) = 36π (একই ফল)।"],
        ["d = 6 ⟹ r = 3.",
         "S = 4πr² = 4π(9) = 36π cm².",
         "Shortcut S = πd² = π(6²) = 36π (same result)."],
        "36π বর্গ সে.মি.", "36π cm²"),

    # Ch13 গ — subtract the volumes via a ratio instead of recomputing each
    (13, 0, "গ"): _v(
        ["সিলিন্ডারের r = 9, h = 18 = 2r ⟹ V = πr²(2r) = 2πr³।",
         "গোলকের V = (4/3)πr³।",
         "অনধিকৃত অংশ = (2 − 4/3)πr³ = (2/3)πr³।",
         "= (2/3)π(729) = 486π ঘন সে.মি."],
        ["Cylinder: r = 9, h = 18 = 2r ⟹ V = πr²(2r) = 2πr³.",
         "Sphere: V = (4/3)πr³.",
         "Unoccupied part = (2 − 4/3)πr³ = (2/3)πr³.",
         "= (2/3)π(729) = 486π cm³."],
        "486π ঘন সে.মি.", "486π cm³"),

    # Ch14 গ — combinations instead of successive conditional probabilities
    (14, 0, "গ"): _v(
        ["মোট 42টি বল থেকে 3টি বাছাইয়ের উপায় C(42, 3) = 11480।",
         "10টি সাদা থেকে 3টি বাছাইয়ের উপায় C(10, 3) = 120।",
         "P = 120/11480 = 3/287 ≈ 0.0105।"],
        ["Ways to choose 3 balls from 42: C(42, 3) = 11480.",
         "Ways to choose 3 white from 10: C(10, 3) = 120.",
         "P = 120/11480 = 3/287 ≈ 0.0105."],
        "3/287", "3/287"),
}
