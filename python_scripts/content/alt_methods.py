# -*- coding: utf-8 -*-
"""Alternative solution methods for the worked examples and exercises.

Every entry is a genuinely different route to the same answer - a second
algebraic method, a diagram/partition count, a symmetry argument or a shorter
examination shortcut.  The decks keep the conventional method as the default
("Show Solution") and reveal these only through the Alternative button.

Keyed by chapter number: a list of (kind, index, alt) where kind is "examples"
or "exercises" and index is the position inside that list.
"""


def A(bn_steps, en_steps, bn_ans=None, en_ans=None):
    return {"bn": {"steps": bn_steps,
                   "answer": bn_ans if bn_ans is not None else ""},
            "en": {"steps": en_steps,
                   "answer": en_ans if en_ans is not None else ""}}


ALT = {}

ALT[1] = [
    ("examples", 1, A(
        ["ভেন চিত্রে দুইটি বৃত্ত ভাগ করি: শুধু A = 30 − 12 = 18, শুধু B = 25 − 12 = 13।",
         "n(A ∪ B) = 18 + 13 + 12 = 43।",
         "n((A ∪ B)′) = 50 − 43 = 7;  n(A \\ B) = 18।"],
        ["Split the Venn diagram: only A = 30 − 12 = 18, only B = 25 − 12 = 13.",
         "n(A ∪ B) = 18 + 13 + 12 = 43.",
         "n((A ∪ B)′) = 50 − 43 = 7;  n(A \\ B) = 18."],
        "43, 7, 18", "43, 7, 18")),
    ("exercises", 1, A(
        ["শুধু A = 35 − 10 = 25, শুধু B = 28 − 10 = 18।",
         "n(A ∪ B) = 25 + 10 + 18 = 53।",
         "n((A ∪ B)′) = 60 − 53 = 7।"],
        ["Only A = 35 − 10 = 25, only B = 28 − 10 = 18.",
         "n(A ∪ B) = 25 + 10 + 18 = 53.",
         "n((A ∪ B)′) = 60 − 53 = 7."],
        "53, 7", "53, 7")),
    ("exercises", 2, A(
        ["রৈখিক ফাংশনের সংক্ষিপ্ত সূত্র: f(x) = mx + b হলে f⁻¹(x) = (x − b)/m।",
         "এখানে m = 2, b = 1 ⟹ f⁻¹(x) = (x − 1)/2।"],
        ["Shortcut for a linear function: if f(x) = mx + b then f⁻¹(x) = (x − b)/m.",
         "Here m = 2, b = 1 ⟹ f⁻¹(x) = (x − 1)/2."],
        "f⁻¹(x) = (x − 1)/2", "f⁻¹(x) = (x − 1)/2")),
]

ALT[2] = [
    ("examples", 0, A(
        ["সরাসরি ভাগ করি: x³ − 4x² + 5x − 2 ÷ (x − 2)।",
         "x²(x − 2) = x³ − 2x² ⟹ ভাগশেষ −2x² + 5x − 2।",
         "−2x(x − 2) = −2x² + 4x ⟹ ভাগশেষ x − 2।",
         "1(x − 2) ⟹ ভাগশেষ 0; ভাগফল x² − 2x + 1 = (x − 1)²।"],
        ["Divide directly: x³ − 4x² + 5x − 2 ÷ (x − 2).",
         "x²(x − 2) = x³ − 2x², leaving −2x² + 5x − 2.",
         "−2x(x − 2) = −2x² + 4x, leaving x − 2.",
         "1(x − 2) leaves remainder 0; quotient x² − 2x + 1 = (x − 1)²."],
        "ভাগশেষ 0; (x − 2) উৎপাদক", "Remainder 0; (x − 2) is a factor")),
    ("examples", 1, A(
        ["সিন্থেটিক ভাগ: সহগ 1, −6, 11, −6 এবং শূন্য 1।",
         "নিচে নামাই: 1; 1·1 = 1 যোগ ⟹ −5; 1·(−5) = −5 যোগ ⟹ 6; 1·6 = 6 যোগ ⟹ 0।",
         "ভাগফল x² − 5x + 6 = (x − 2)(x − 3)।",
         "∴ x³ − 6x² + 11x − 6 = (x − 1)(x − 2)(x − 3)।"],
        ["Synthetic division with coefficients 1, −6, 11, −6 and zero 1.",
         "Bring down 1; add 1·1 = 1 ⟹ −5; add 1·(−5) = −5 ⟹ 6; add 1·6 = 6 ⟹ 0.",
         "Quotient x² − 5x + 6 = (x − 2)(x − 3).",
         "∴ x³ − 6x² + 11x − 6 = (x − 1)(x − 2)(x − 3)."],
        "(x − 1)(x − 2)(x − 3)", "(x − 1)(x − 2)(x − 3)")),
    ("exercises", 0, A(
        ["সহগ তুলনা: x³ − 3x² + kx − 6 = (x − 2)(x² + ax + b)।",
         "x² সহগ: a − 2 = −3 ⟹ a = −1; ধ্রুবক: −2b = −6 ⟹ b = 3।",
         "x সহগ: b − 2a = 3 + 2 = 5 ⟹ k = 5।"],
        ["Compare coefficients: x³ − 3x² + kx − 6 = (x − 2)(x² + ax + b).",
         "x² coefficient: a − 2 = −3 ⟹ a = −1; constant: −2b = −6 ⟹ b = 3.",
         "x coefficient: b − 2a = 3 + 2 = 5 ⟹ k = 5."],
        "k = 5", "k = 5")),
    ("exercises", 1, A(
        ["শূন্য অনুমান: x = −1 বসিয়ে 0 পাই ⟹ (x + 1) উৎপাদক।",
         "সিন্থেটিক ভাগে সহগ 1, 6, 11, 6; ভাগফল x² + 5x + 6।",
         "x² + 5x + 6 = (x + 2)(x + 3)।",
         "∴ x³ + 6x² + 11x + 6 = (x + 1)(x + 2)(x + 3)।"],
        ["Guess a zero: x = −1 gives 0 ⟹ (x + 1) is a factor.",
         "Synthetic division on 1, 6, 11, 6 gives quotient x² + 5x + 6.",
         "x² + 5x + 6 = (x + 2)(x + 3).",
         "∴ x³ + 6x² + 11x + 6 = (x + 1)(x + 2)(x + 3)."],
        "(x + 1)(x + 2)(x + 3)", "(x + 1)(x + 2)(x + 3)")),
]

ALT[3] = [
    ("examples", 0, A(
        ["3-4-5 পিথাগোরীয় ত্রয়ী চিনি — ভূমি ও লম্বের অনুপাত 3 : 4।",
         "এখানে ভূমি 3, লম্ব 4 ⟹ অতিভুজ = 5 (কোনো স্কেলিং লাগেনি)।",
         "যাচাই: 3² + 4² = 9 + 16 = 25 = 5² ✓"],
        ["Recognise the 3-4-5 Pythagorean triple: base and height in ratio 3 : 4.",
         "Here base 3, height 4 ⟹ hypotenuse = 5 (no scaling needed).",
         "Check: 3² + 4² = 9 + 16 = 25 = 5² ✓"],
        "5 cm", "5 cm")),
    ("exercises", 1, A(
        ["সদৃশ ত্রিভুজের ক্ষেত্রফলের অনুপাত = বাহুর অনুপাতের বর্গ।",
         "বাহুর অনুপাত 2 : 3 ⟹ ক্ষেত্রফলের অনুপাত 4 : 9।",
         "4 একক ↔ 20 ⟹ 9 একক ↔ 20 × 9/4 = 45 বর্গ একক।"],
        ["Areas of similar triangles are in the square of the side ratio.",
         "Side ratio 2 : 3 ⟹ area ratio 4 : 9.",
         "4 units ↔ 20, so 9 units ↔ 20 × 9/4 = 45 square units."],
        "45 বর্গ একক", "45 square units")),
]

ALT[5] = [
    ("examples", 0, A(
        ["পূর্ণ বর্গে প্রকাশ: 2x² − 5x + 3 = 2(x² − 5x/2) + 3।",
         "= 2[(x − 5/4)² − 25/16] + 3 = 2(x − 5/4)² − 25/8 + 3।",
         "= 2(x − 5/4)² − 1/8 = 0 ⟹ (x − 5/4)² = 1/16।",
         "x − 5/4 = ±1/4 ⟹ x = 3/2 অথবা x = 1।"],
        ["Complete the square: 2x² − 5x + 3 = 2(x² − 5x/2) + 3.",
         "= 2[(x − 5/4)² − 25/16] + 3 = 2(x − 5/4)² − 25/8 + 3.",
         "= 2(x − 5/4)² − 1/8 = 0 ⟹ (x − 5/4)² = 1/16.",
         "x − 5/4 = ±1/4 ⟹ x = 3/2 or x = 1."],
        "x = 3/2, 1", "x = 3/2, 1")),
    ("examples", 1, A(
        ["মূল সরাসরি: x² − 5x + 6 = (x − 2)(x − 3) ⟹ α = 2, β = 3।",
         "α² + β² = 4 + 9 = 13।"],
        ["Find the roots directly: x² − 5x + 6 = (x − 2)(x − 3) ⟹ α = 2, β = 3.",
         "α² + β² = 4 + 9 = 13."],
        "13", "13")),
    ("exercises", 0, A(
        ["সমান মূল ⟹ বর্গাকার রূপ: x² + kx + 9 = (x + r)²।",
         "x² সহগ তুলনা: 2r = k; ধ্রুবক: r² = 9 ⟹ r = ±3।",
         "∴ k = 2r = ±6।"],
        ["Equal roots ⟹ a perfect square: x² + kx + 9 = (x + r)².",
         "Compare: 2r = k and r² = 9 ⟹ r = ±3.",
         "∴ k = 2r = ±6."],
        "k = ±6", "k = ±6")),
    ("exercises", 1, A(
        ["সূত্র ব্যবহার করি: a = 1, b = −3, c = −10।",
         "x = [3 ± √(9 + 40)]/2 = [3 ± 7]/2।",
         "⟹ x = 5 অথবা x = −2।"],
        ["Use the formula with a = 1, b = −3, c = −10.",
         "x = [3 ± √(9 + 40)]/2 = [3 ± 7]/2.",
         "⟹ x = 5 or x = −2."],
        "x = 5, −2", "x = 5, −2")),
]

ALT[6] = [
    ("examples", 1, A(
        ["প্যারাবোলা y = x² − 5x + 6 উপরিমুখী, মূল 2 ও 3।",
         "লেখ x-অক্ষের নিচে থাকে কেবল মূল দুইটির মাঝে।",
         "∴ সমাধান: 2 < x < 3 (সংখ্যারেখায় ছোট বৃত্তচিহ্ন)।"],
        ["The parabola y = x² − 5x + 6 opens upward with roots 2 and 3.",
         "It lies below the x-axis only between the roots.",
         "∴ solution: 2 < x < 3 (open circles on the number line)."],
        "2 < x < 3", "2 < x < 3")),
    ("exercises", 0, A(
        ["উভয় পক্ষ বর্গ করি: (x − 2)² < 16।",
         "x² − 4x + 4 − 16 < 0 ⟹ x² − 4x − 12 < 0।",
         "(x − 6)(x + 2) < 0 ⟹ −2 < x < 6।"],
        ["Square both sides: (x − 2)² < 16.",
         "x² − 4x + 4 − 16 < 0 ⟹ x² − 4x − 12 < 0.",
         "(x − 6)(x + 2) < 0 ⟹ −2 < x < 6."],
        "−2 < x < 6", "−2 < x < 6")),
    ("exercises", 1, A(
        ["উৎপাদকে: (x − 2)(x + 2) ≥ 0।",
         "সংখ্যারেখায় চিহ্ন পরীক্ষা: x < −2 হলে (+), −2 < x < 2 হলে (−), x > 2 হলে (+)।",
         "শূন্যস্থলসহ গ্রহণ ⟹ x ≤ −2 অথবা x ≥ 2।"],
        ["Factorise: (x − 2)(x + 2) ≥ 0.",
         "Sign test on the number line: positive for x < −2, negative in between, positive for x > 2.",
         "Include the zeros ⟹ x ≤ −2 or x ≥ 2."],
        "x ≤ −2 বা x ≥ 2", "x ≤ −2 or x ≥ 2")),
]

ALT[7] = [
    ("examples", 0, A(
        ["ধরি S = 1 + 1/2 + 1/4 + …; প্রথম পদ বাদে বাকি অংশ S/2।",
         "S = 1 + S/2 ⟹ S/2 = 1 ⟹ S = 2।"],
        ["Let S = 1 + 1/2 + 1/4 + …; after the first term the rest is S/2.",
         "S = 1 + S/2 ⟹ S/2 = 1 ⟹ S = 2."],
        "2", "2")),
    ("examples", 1, A(
        ["পুনরাবৃত্ত অঙ্কের নিয়ম: এক অঙ্ক পুনরাবৃত্ত হলে ভগ্নাংশ = অঙ্ক/9।",
         "0.333… = 3/9 = 1/3।"],
        ["Repeating-digit rule: a single repeating digit gives digit/9.",
         "0.333… = 3/9 = 1/3."],
        "1/3", "1/3")),
    ("exercises", 0, A(
        ["দুই অঙ্ক পুনরাবৃত্ত: ভগ্নাংশ = পুনরাবৃত্ত অংশ/99।",
         "0.121212… = 12/99 = 4/33।"],
        ["Two repeating digits: fraction = repeating block/99.",
         "0.121212… = 12/99 = 4/33."],
        "4/33", "4/33")),
    ("exercises", 1, A(
        ["ধরি S = 8 + 4 + 2 + …; প্রথম পদ বাদে বাকি অংশ S/2।",
         "S = 8 + S/2 ⟹ S/2 = 8 ⟹ S = 16।"],
        ["Let S = 8 + 4 + 2 + …; after the first term the rest is S/2.",
         "S = 8 + S/2 ⟹ S/2 = 8 ⟹ S = 16."],
        "16", "16")),
]

ALT[8] = [
    ("examples", 0, A(
        ["পূরক কোণ ব্যবহার: sin75° = cos(90° − 75°) = cos15°।",
         "cos15° = cos(45° − 30°) = cos45°cos30° + sin45°sin30°।",
         "= (√2/2)(√3/2) + (√2/2)(1/2) = (√6 + √2)/4।"],
        ["Use the co-function: sin75° = cos(90° − 75°) = cos15°.",
         "cos15° = cos(45° − 30°) = cos45°cos30° + sin45°sin30°.",
         "= (√2/2)(√3/2) + (√2/2)(1/2) = (√6 + √2)/4."],
        "(√6 + √2)/4", "(√6 + √2)/4")),
    ("examples", 1, A(
        ["sin²θ + cos²θ = 1-কে cos²θ দিয়ে ভাগ করি।",
         "sin²θ/cos²θ + 1 = 1/cos²θ ⟹ tan²θ + 1 = sec²θ।"],
        ["Divide sin²θ + cos²θ = 1 by cos²θ.",
         "sin²θ/cos²θ + 1 = 1/cos²θ ⟹ tan²θ + 1 = sec²θ."],
        "sec²θ", "sec²θ")),
    ("exercises", 1, A(
        ["sinx-এ দ্বিঘাত: 2s² − s − 1 = 0 ⟹ (2s + 1)(s − 1) = 0, যেখানে s = sinx।",
         "sinx = 1 ⟹ x = π/2;  sinx = −1/2 ⟹ x = 7π/6, 11π/6 (0 ≤ x < 2π)।"],
        ["Quadratic in sinx: 2s² − s − 1 = 0 ⟹ (2s + 1)(s − 1) = 0 with s = sinx.",
         "sinx = 1 ⟹ x = π/2;  sinx = −1/2 ⟹ x = 7π/6, 11π/6 (0 ≤ x < 2π)."],
        "x = π/2, 7π/6, 11π/6", "x = π/2, 7π/6, 11π/6")),
]

ALT[9] = [
    ("examples", 0, A(
        ["উভয় পক্ষে log₂ নিই: x = log₂8 = log₂(2³) = 3।",
         "অথবা 2³ = 8 মিলিয়ে সরাসরি x = 3।"],
        ["Take log₂ of both sides: x = log₂8 = log₂(2³) = 3.",
         "Or match 2³ = 8 directly to get x = 3."],
        "x = 3", "x = 3")),
    ("examples", 1, A(
        ["লগের গুণন সূত্র: log₂[x(x − 3)] = 2।",
         "⟹ x(x − 3) = 2² = 4 ⟹ x² − 3x − 4 = 0।",
         "(x − 4)(x + 1) = 0 ⟹ x = 4 (x = −1 অগ্রহণযোগ্য, কারণ log₂(−1) অসংজ্ঞায়িত)।"],
        ["Product rule: log₂[x(x − 3)] = 2.",
         "⟹ x(x − 3) = 2² = 4 ⟹ x² − 3x − 4 = 0.",
         "(x − 4)(x + 1) = 0 ⟹ x = 4 (x = −1 is rejected since log₂(−1) is undefined)."],
        "x = 4", "x = 4")),
]

ALT[10] = [
    ("examples", 0, A(
        ["দুইবার বর্গ ব্যবহার: (2x + 3)² = 4x² + 12x + 9।",
         "(2x + 3)⁴ = (4x² + 12x + 9)²।",
         "= 16x⁴ + 96x³ + 216x² + 216x + 81 (পদ মিলিয়ে)।"],
        ["Square twice: (2x + 3)² = 4x² + 12x + 9.",
         "(2x + 3)⁴ = (4x² + 12x + 9)².",
         "= 16x⁴ + 96x³ + 216x² + 216x + 81 (collecting terms)."],
        "16x⁴ + 96x³ + 216x² + 216x + 81",
        "16x⁴ + 96x³ + 216x² + 216x + 81")),
    ("examples", 1, A(
        ["পঞ্চম পদে r = 4: T₅ = C(6, 4) x^(6−4) 2⁴।",
         "= 15 · x² · 16 = 240x²।"],
        ["For the fifth term r = 4: T₅ = C(6, 4) x^(6−4) 2⁴.",
         "= 15 · x² · 16 = 240x²."],
        "240x²", "240x²")),
    ("exercises", 1, A(
        ["x³ পদে r = 3: T₄ = C(5, 3) 2^(5−3) (3x)³।",
         "= 10 · 4 · 27x³ = 1080x³ ⟹ সহগ 1080।"],
        ["For x³ take r = 3: T₄ = C(5, 3) 2^(5−3) (3x)³.",
         "= 10 · 4 · 27x³ = 1080x³ ⟹ coefficient 1080."],
        "1080", "1080")),
]

ALT[11] = [
    ("examples", 0, A(
        ["x-পার্থক্য = 4 − 1 = 3, y-পার্থক্য = 6 − 2 = 4।",
         "পিথাগোরাস: d = √(3² + 4²) = √25 = 5 একক।"],
        ["x-difference = 4 − 1 = 3, y-difference = 6 − 2 = 4.",
         "Pythagoras: d = √(3² + 4²) = √25 = 5 units."],
        "5 একক", "5 units")),
    ("examples", 1, A(
        ["y = mx + c রূপে ধরিঃ 3 = 2(2) + c ⟹ c = −1।",
         "∴ y = 2x − 1।"],
        ["Use y = mx + c: 3 = 2(2) + c ⟹ c = −1.",
         "∴ y = 2x − 1."],
        "y = 2x − 1", "y = 2x − 1")),
    ("exercises", 0, A(
        ["অনুপাত 1 : 1 রেখে sectional formula: ((1·5 + 1·1)/2, (1·6 + 1·2)/2)।",
         "= (6/2, 8/2) = (3, 4)।"],
        ["Section formula with ratio 1 : 1: ((1·5 + 1·1)/2, (1·6 + 1·2)/2).",
         "= (6/2, 8/2) = (3, 4)."],
        "(3, 4)", "(3, 4)")),
    ("exercises", 1, A(
        ["ত্রিভুজটি সমকোণী: ভূমি 4, উচ্চতা 3 (লম্ব অক্ষদ্বয় বরাবর)।",
         "ক্ষেত্রফল = ½ × ভূমি × উচ্চতা = ½ × 4 × 3 = 6 বর্গ একক।"],
        ["The triangle is right angled with base 4 and height 3 along the axes.",
         "Area = ½ × base × height = ½ × 4 × 3 = 6 square units."],
        "6 বর্গ একক", "6 square units")),
]

ALT[12] = [
    ("examples", 0, A(
        ["ডট গুণফল ব্যবহার: |a|² = a·a = 3² + 4² = 25।",
         "⟹ |a| = 5; একক ভেক্টর = a/|a| = (3/5)î + (4/5)ĵ।"],
        ["Use the dot product: |a|² = a·a = 3² + 4² = 25.",
         "⟹ |a| = 5; unit vector = a/|a| = (3/5)î + (4/5)ĵ."],
        "|a| = 5, â = (3/5)î + (4/5)ĵ", "|a| = 5, â = (3/5)î + (4/5)ĵ")),
    ("exercises", 1, A(
        ["লম্বতা মানে ভেক্টর দুইটির ঢালের গুণফল −1।",
         "a-এর ঢাল = 2/k, b-এর ঢাল = 6/3 = 2।",
         "(2/k)(2) = −1 ⟹ k = −4।"],
        ["Perpendicular vectors have slopes whose product is −1.",
         "Slope of a = 2/k, slope of b = 6/3 = 2.",
         "(2/k)(2) = −1 ⟹ k = −4."],
        "k = −4", "k = −4")),
]

ALT[13] = [
    ("exercises", 1, A(
        ["সিলিন্ডার = ভূমির ক্ষেত্রফল × উচ্চতা।",
         "ভূমির ক্ষেত্রফল = π(5)² = 25π; V = 25π × 10 = 250π ঘন সে.মি.।"],
        ["Cylinder = base area × height.",
         "Base area = π(5)² = 25π; V = 25π × 10 = 250π cm³."],
        "250π ঘন সে.মি.", "250π cm³")),
]

ALT[14] = [
    ("examples", 0, A(
        ["পূরক ঘটনা: P(জোড়) = 1 − P(বিজোড়)।",
         "বিজোড় = {1, 3, 5} ⟹ 3/6 = 1/2 ⟹ P(জোড়) = 1 − 1/2 = 1/2।"],
        ["Complement: P(even) = 1 − P(odd).",
         "Odd = {1, 3, 5} ⟹ 3/6 = 1/2 ⟹ P(even) = 1 − 1/2 = 1/2."],
        "1/2", "1/2")),
    ("examples", 1, A(
        ["যোগফল 8 দেওয়া জোড়াগুলো লিখি: (2,6), (3,5), (4,4), (5,3), (6,2)।",
         "মোট 36টি সমসম্ভাব্য ফল ⟹ P = 5/36।"],
        ["List the pairs summing to 8: (2,6), (3,5), (4,4), (5,3), (6,2).",
         "There are 36 equally likely outcomes ⟹ P = 5/36."],
        "5/36", "5/36")),
    ("exercises", 0, A(
        ["স্বাধীন ঘটনার গুণন সূত্র: P(HH) = P(H) × P(H)।",
         "= (1/2)(1/2) = 1/4।"],
        ["Multiplication rule for independent events: P(HH) = P(H) × P(H).",
         "= (1/2)(1/2) = 1/4."],
        "1/4", "1/4")),
]
