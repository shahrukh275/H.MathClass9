# -*- coding: utf-8 -*-
"""Verified SSC board Creative Questions (CQ) used inside the chapter decks.

Provenance: questions, sub-questions and marks are transcribed from the public
RKP question bank pages for the SSC Higher Mathematics (126) papers, which print
the board and year for every item (see `fetch_board.py` for the retrieval and
`verified_board_questions/raw.json` for the untouched scrape).

Every answer here was recomputed independently - the published answer text was
used only as a cross-check, never copied.  Sub-questions are stored one by one
so each can be hidden behind its own button and revealed line by line.

Layout of an entry:
    title            deck title for the CQ
    source           provenance badge (board / year)
    statement        the stimulus (stem)
    parts            exam sub-questions: key, marks, text (bn/en)
    part_solutions   one solution per part key
"""


def B(bn, en):
    return {"bn": bn, "en": en}


def S(bn_steps, en_steps, bn_ans, en_ans):
    return {"bn": {"steps": bn_steps, "answer": bn_ans},
            "en": {"steps": en_steps, "answer": en_ans}}


def P(key, marks, bn, en):
    return {"key": key, "marks": marks, "text": B(bn, en)}


def cq(title_bn, title_en, board_bn, board_en, stem_bn, stem_en, parts, sols):
    return {
        "title": B(title_bn, title_en),
        "source": B("বোর্ড সৃজনশীল · %s" % board_bn, "Board CQ · %s" % board_en),
        "statement": B(stem_bn, stem_en),
        "parts": parts,
        "part_solutions": [{"kind": k, **s} for k, s in sols],
    }


BOARD_CQ = {}

# --------------------------------------------------------------------------
# Chapter 1 — Sets and Functions.  Dinajpur Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[1] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "দিনাজপুর বোর্ড ২০২৫", "Dinajpur Board 2025",
       "(i) f : R → R, f(x) = 1/√(3x − 2)।  (ii) S = {(x, y) : 4x² + 4y² − 256 = 0 এবং y ≥ 0} একটি অন্বয়।",
       "(i) f : R → R, f(x) = 1/√(3x − 2).  (ii) S = {(x, y) : 4x² + 4y² − 256 = 0 and y ≥ 0} is a relation.",
       [P("ক", "২", "f এর ডোমেন নির্ণয় কর।", "Find the domain of f."),
        P("খ", "৪", "f একটি সার্বিক ফাংশন কিনা তা নির্ধারণ কর।",
          "Decide whether f is an onto (surjective) function."),
        P("গ", "৪", "S অন্বয়ের লেখচিত্র অঙ্কন কর এবং S অন্বয়টি ফাংশন কিনা তা লেখচিত্র হতে নির্ণয় কর।",
          "Draw the graph of S and use it to decide whether S is a function.")],
       [("ক", S(
           ["দেওয়া আছে, f(x) = 1/√(3x − 2)।",
            "বর্গমূল ও ভগ্নাংশ বাস্তব হতে হবে, তাই 3x − 2 > 0 চাই (শূন্য হলে হর শূন্য হয়)।",
            "3x > 2 ⟹ x > 2/3।",
            "∴ ডোমেন D_f = (2/3, ∞)।"],
           ["Given f(x) = 1/√(3x − 2).",
            "The root and the fraction are real only when 3x − 2 > 0 (zero would divide by 0).",
            "3x > 2 ⟹ x > 2/3.",
            "∴ domain D_f = (2/3, ∞)."],
           "D_f = (2/3, ∞)", "D_f = (2/3, ∞)")),
        ("খ", S(
           ["কোডোমেন R; x > 2/3 হলে 3x − 2 > 0, তাই f(x) > 0 — রেঞ্জ (0, ∞)-এর ভিতরে।",
            "y = 1/√(3x − 2) ⟹ 3x − 2 = 1/y² ⟹ x = (1/y² + 2)/3; প্রতিটি y > 0-এর জন্য অনুমোদিত x পাওয়া যায়।",
            "কিন্তু y ≤ 0 হলে x পাওয়া যায় না, তাই রেঞ্জ = (0, ∞) ≠ R।",
            "∴ f সার্বিক নয় (তবে এক-এক)।"],
           ["Codomain is R; for x > 2/3 we get f(x) > 0, so the range sits inside (0, ∞).",
            "y = 1/√(3x − 2) ⟹ 3x − 2 = 1/y² ⟹ x = (1/y² + 2)/3, which is admissible for every y > 0.",
            "But no x gives y ≤ 0, so range = (0, ∞) ≠ R.",
            "∴ f is not onto (it is one-one)."],
           "সার্বিক নয়; রেঞ্জ (0, ∞) ≠ R", "Not onto; range (0, ∞) ≠ R")),
        ("গ", S(
           ["4x² + 4y² − 256 = 0 ⟹ x² + y² = 64 ⟹ কেন্দ্র (0, 0), ব্যাসার্ধ 8।",
            "y ≥ 0 শর্তে বৃত্তের শুধু উপরের অর্ধাংশ পাওয়া যায় — লেখটি উপরের অর্ধবৃত্ত।",
            "x ∈ [−8, 8] এবং y = √(64 − x²) ≥ 0 — প্রতিটি x-এর জন্য y একটিই।",
            "লম্ব-রেখা পরীক্ষা: যেকোনো লম্ব রেখা অর্ধবৃত্তকে একবারই ছেদ করে।",
            "∴ S একটি ফাংশন; ডোমেন [−8, 8], রেঞ্জ [0, 8]।"],
           ["4x² + 4y² − 256 = 0 ⟹ x² + y² = 64, centre (0, 0), radius 8.",
            "The condition y ≥ 0 keeps only the upper half — the graph is an upper semicircle.",
            "For x ∈ [−8, 8], y = √(64 − x²) ≥ 0 is single valued.",
            "Vertical-line test: every vertical line meets the semicircle once.",
            "∴ S is a function; domain [−8, 8], range [0, 8]."],
           "ফাংশন; ডোমেন [−8, 8], রেঞ্জ [0, 8]",
           "A function; domain [−8, 8], range [0, 8]")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 2 — Algebraic Expressions.  Rajshahi Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[2] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "রাজশাহী বোর্ড ২০২৫", "Rajshahi Board 2025",
       "f(x) = (x − 3)/(2x − 4), x ≠ 2 এবং P(x) = 3x³/[(x − 2)(x − 3)(x − 4)]।",
       "f(x) = (x − 3)/(2x − 4), x ≠ 2 and P(x) = 3x³/[(x − 2)(x − 3)(x − 4)].",
       [P("ক", "২", "x³ + 8x² + kx + 25 বহুপদীর একটি উৎপাদক (x + 5) হলে k এর মান নির্ণয় কর।",
          "If (x + 5) is a factor of x³ + 8x² + kx + 25, find k."),
        P("খ", "৪", "f⁻¹(x) = x হলে x এর মান নির্ণয় কর।",
          "If f⁻¹(x) = x, find x."),
        P("গ", "৪", "P(x) কে আংশিক ভগ্নাংশে প্রকাশ কর।",
          "Express P(x) in partial fractions.")],
       [("ক", S(
           ["ধরি g(x) = x³ + 8x² + kx + 25।",
            "উৎপাদক উপপাদ্য: (x + 5) উৎপাদক ⟹ g(−5) = 0।",
            "g(−5) = −125 + 200 − 5k + 25 = 100 − 5k।",
            "100 − 5k = 0 ⟹ k = 20।"],
           ["Let g(x) = x³ + 8x² + kx + 25.",
            "Factor theorem: (x + 5) is a factor ⟹ g(−5) = 0.",
            "g(−5) = −125 + 200 − 5k + 25 = 100 − 5k.",
            "100 − 5k = 0 ⟹ k = 20."],
           "k = 20", "k = 20")),
        ("খ", S(
           ["y = (x − 3)/(2x − 4) ⟹ 2xy − 4y = x − 3।",
            "x(2y − 1) = 4y − 3 ⟹ x = (4y − 3)/(2y − 1)।",
            "∴ f⁻¹(x) = (4x − 3)/(2x − 1)।",
            "f⁻¹(x) = x ⟹ (4x − 3)/(2x − 1) = x ⟹ 2x² − x = 4x − 3।",
            "2x² − 5x + 3 = 0 ⟹ (2x − 3)(x − 1) = 0 ⟹ x = 1, 3/2।"],
           ["y = (x − 3)/(2x − 4) ⟹ 2xy − 4y = x − 3.",
            "x(2y − 1) = 4y − 3 ⟹ x = (4y − 3)/(2y − 1).",
            "∴ f⁻¹(x) = (4x − 3)/(2x − 1).",
            "f⁻¹(x) = x ⟹ (4x − 3)/(2x − 1) = x ⟹ 2x² − x = 4x − 3.",
            "2x² − 5x + 3 = 0 ⟹ (2x − 3)(x − 1) = 0 ⟹ x = 1, 3/2."],
           "x = 1, 3/2", "x = 1, 3/2")),
        ("গ", S(
           ["(x − 2)(x − 3)(x − 4) = x³ − 9x² + 26x − 24 (লব-হরের মাত্রা সমান, তাই আগে ভাগ করি)।",
            "3x³ = 3(x³ − 9x² + 26x − 24) + (27x² − 78x + 72)।",
            "∴ P(x) = 3 + (27x² − 78x + 72)/[(x − 2)(x − 3)(x − 4)]।",
            "ধরি 27x² − 78x + 72 = A(x − 3)(x − 4) + B(x − 2)(x − 4) + C(x − 2)(x − 3)।",
            "x = 2 ⟹ 24 = 2A ⟹ A = 12;  x = 3 ⟹ 81 = −B ⟹ B = −81;  x = 4 ⟹ 192 = 2C ⟹ C = 96।",
            "∴ P(x) = 3 + 12/(x − 2) − 81/(x − 3) + 96/(x − 4)।"],
           ["(x − 2)(x − 3)(x − 4) = x³ − 9x² + 26x − 24; degrees are equal, so divide first.",
            "3x³ = 3(x³ − 9x² + 26x − 24) + (27x² − 78x + 72).",
            "∴ P(x) = 3 + (27x² − 78x + 72)/[(x − 2)(x − 3)(x − 4)].",
            "Let 27x² − 78x + 72 = A(x − 3)(x − 4) + B(x − 2)(x − 4) + C(x − 2)(x − 3).",
            "x = 2 ⟹ 24 = 2A ⟹ A = 12;  x = 3 ⟹ 81 = −B ⟹ B = −81;  x = 4 ⟹ 192 = 2C ⟹ C = 96.",
            "∴ P(x) = 3 + 12/(x − 2) − 81/(x − 3) + 96/(x − 4)."],
           "3 + 12/(x − 2) − 81/(x − 3) + 96/(x − 4)",
           "3 + 12/(x − 2) − 81/(x − 3) + 96/(x − 4)")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 3 — Geometry (theorems).  Rajshahi Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[3] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "রাজশাহী বোর্ড ২০২৫", "Rajshahi Board 2025",
       "PQRS চতুর্ভুজটি বৃত্তে অন্তর্লিখিত, যার PR ও QS দুটি কর্ণ এবং ∠QPR < ∠SPR।",
       "PQRS is a cyclic quadrilateral with diagonals PR and QS, and ∠QPR < ∠SPR.",
       [P("ক", "২", "একটি সমবাহু ত্রিভুজের পরিসীমা 12 সে.মি. হলে এর মধ্যমাত্রয়ের সমষ্টি নির্ণয় কর।",
          "The perimeter of an equilateral triangle is 12 cm; find the sum of its three medians."),
        P("খ", "৪", "প্রমাণ কর যে, PR · QS = PQ · SR + PS · QR।",
          "Prove that PR · QS = PQ · SR + PS · QR."),
        P("গ", "৪", "যদি ∠QPR = ∠SPR হয় এবং PR, QS কে T বিন্দুতে ছেদ করে, তবে প্রমাণ কর যে, PT² = PQ · PS − QT · TS।",
          "If ∠QPR = ∠SPR and PR meets QS at T, prove that PT² = PQ · PS − QT · TS.")],
       [("ক", S(
           ["পরিসীমা 12 ⟹ বাহু a = 12/3 = 4 সে.মি.।",
            "সমবাহু ত্রিভুজের মধ্যমা = (√3/2)a = (√3/2)·4 = 2√3 সে.মি.।",
            "তিনটি মধ্যমা সমান, তাই যোগফল = 3 × 2√3 = 6√3 সে.মি. ≈ 10.39 সে.মি.।"],
           ["Perimeter 12 ⟹ side a = 12/3 = 4 cm.",
            "Median of an equilateral triangle = (√3/2)a = (√3/2)·4 = 2√3 cm.",
            "All three medians are equal, so the sum = 3 × 2√3 = 6√3 cm ≈ 10.39 cm."],
           "6√3 সে.মি. (≈ 10.39)", "6√3 cm (≈ 10.39)")),
        ("খ", S(
           ["PR-এর উপর K এমনভাবে নিই যাতে ∠QPK = ∠RQS হয়।",
            "∠PQK = ∠SQR (একই চাপ QR-এর উপর কোণ) ⟹ △PQK ~ △SQR।",
            "সাদৃশ্য থেকে PK/SR = PQ/SQ ⟹ PK = PQ · SR / SQ।",
            "আবার ∠PKQ = 180° − ∠QRS = ∠QPS (বৃত্তস্থ চতুর্ভুজের বিপরীত কোণ) এবং ∠KQR = ∠PQS ⟹ △KQR ~ △PQS।",
            "সাদৃশ্য থেকে KR/PS = QR/QS ⟹ KR = QR · PS / QS।",
            "∴ PR = PK + KR = (PQ · SR + QR · PS)/QS ⟹ PR · QS = PQ · SR + PS · QR (প্রমাণিত)।"],
           ["Take K on PR with ∠QPK = ∠RQS.",
            "∠PQK = ∠SQR (angles in the same segment QR) ⟹ △PQK ~ △SQR.",
            "Hence PK/SR = PQ/SQ ⟹ PK = PQ · SR / SQ.",
            "Also ∠PKQ = 180° − ∠QRS = ∠QPS (opposite angles of a cyclic quadrilateral) and ∠KQR = ∠PQS ⟹ △KQR ~ △PQS.",
            "Hence KR/PS = QR/QS ⟹ KR = QR · PS / QS.",
            "∴ PR = PK + KR = (PQ · SR + QR · PS)/QS ⟹ PR · QS = PQ · SR + PS · QR (proved)."],
           "PR · QS = PQ · SR + PS · QR",
           "PR · QS = PQ · SR + PS · QR")),
        ("গ", S(
           ["∠QPT = ∠QPR = ∠SPR = ∠RPS (প্রদত্ত)।",
            "T, QS-এর উপর, তাই ∠PQT = ∠PQS; আর ∠PRS-ও একই চাপ PS-এর উপর কোণ ⟹ ∠PQT = ∠PRS।",
            "∴ △PQT ~ △PRS ⟹ PT/PS = PQ/PR ⟹ PQ · PS = PT · PR।      … (i)",
            "জ্যা PR ও QS, T-তে ছেদ করে ⟹ PT · TR = QT · TS।      … (ii)",
            "PR = PT + TR, তাই (i) থেকে: PT² + PT · TR = PQ · PS।",
            "(ii) বসিয়ে: PT² + QT · TS = PQ · PS ⟹ PT² = PQ · PS − QT · TS (প্রমাণিত)।"],
           ["∠QPT = ∠QPR = ∠SPR = ∠RPS (given).",
            "T lies on QS, so ∠PQT = ∠PQS; but ∠PRS subtends the same arc PS ⟹ ∠PQT = ∠PRS.",
            "∴ △PQT ~ △PRS ⟹ PT/PS = PQ/PR ⟹ PQ · PS = PT · PR.      … (i)",
            "Chords PR and QS meet at T ⟹ PT · TR = QT · TS.      … (ii)",
            "Since PR = PT + TR, (i) gives PT² + PT · TR = PQ · PS.",
            "Using (ii): PT² + QT · TS = PQ · PS ⟹ PT² = PQ · PS − QT · TS (proved)."],
           "PT² = PQ · PS − QT · TS", "PT² = PQ · PS − QT · TS")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 4 — Geometric Construction.  Chattogram Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[4] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "চট্টগ্রাম বোর্ড ২০২৫", "Chattogram Board 2025",
       "M, N, O, P বিন্দুচারটি একটি বৃত্তে অবস্থিত (চিত্র), অর্থাৎ MNOP একটি বৃত্তস্থ চতুর্ভুজ।",
       "The four points M, N, O, P lie on a circle (see figure), i.e. MNOP is a cyclic quadrilateral.",
       [P("ক", "২", "এমন একটি বৃত্ত অঙ্কন কর যা দুইটি নির্দিষ্ট বিন্দু দিয়ে যায় এবং যার কেন্দ্র একটি নির্দিষ্ট সরলরেখার উপর অবস্থিত।",
          "Construct a circle passing through two fixed points whose centre lies on a given line."),
        P("খ", "৪", "প্রমাণ কর যে, MO · NP = MN · OP + MP · ON।",
          "Prove that MO · NP = MN · OP + MP · ON."),
        P("গ", "৪", "NP এর মধ্যবিন্দু T হলে প্রমাণ কর যে, MN² + MP² = 2(MT² + NT²)।",
          "If T is the midpoint of NP, prove that MN² + MP² = 2(MT² + NT²).")],
       [("ক", S(
           ["MN রেখাংশ আঁকি এবং প্রদত্ত সরলরেখা l আঁকি।",
            "MN-এর লম্ব সমদ্বিখণ্ডক আঁকি (দুই প্রান্ত থেকে সমান ব্যাসার্ধের চাপ)।",
            "লম্ব সমদ্বিখণ্ডক l-কে O বিন্দুতে ছেদ করে — O-ই কাঙ্ক্ষিত কেন্দ্র।",
            "কেন্দ্র O, ব্যাসার্ধ OM দিয়ে বৃত্ত আঁকি; OM = ON বলে বৃত্তটি M ও N উভয় বিন্দু দিয়ে যায়।",
            "∴ অঙ্কিত বৃত্তটিই কাঙ্ক্ষিত বৃত্ত (শুধু অঙ্কনের চিহ্ন আবশ্যক)।"],
           ["Draw segment MN and the given line l.",
            "Construct the perpendicular bisector of MN (equal arcs from M and N).",
            "Let it meet l at O — O is the required centre.",
            "With centre O and radius OM draw the circle; OM = ON, so it passes through both M and N.",
            "∴ this circle is the required one (construction marks only)."],
           "কেন্দ্র O = MN-এর লম্ব সমদ্বিখণ্ডক ∩ l",
           "Centre O = perpendicular bisector of MN ∩ l")),
        ("খ", S(
           ["MO-এর উপর K এমনভাবে নিই যাতে ∠MNK = ∠PNO হয়।",
            "∠NMK = ∠NMO = ∠NPO (একই চাপ NO) ⟹ △MNK ~ △PNO।",
            "∴ MK/PO = MN/PN ⟹ MK = MN · OP / NP।      … (i)",
            "∠KNO = ∠MNO − ∠MNK = ∠MNO − ∠PNO = ∠MNP, এবং ∠NKO = 180° − ∠NOP = ∠NMP ⟹ △KNO ~ △MNP।",
            "∴ KO/MP = NO/NP ⟹ KO = MP · ON / NP।      … (ii)",
            "(i) + (ii): MO = (MN · OP + MP · ON)/NP ⟹ MO · NP = MN · OP + MP · ON (প্রমাণিত)।"],
           ["Take K on MO such that ∠MNK = ∠PNO.",
            "∠NMK = ∠NMO = ∠NPO (same arc NO) ⟹ △MNK ~ △PNO.",
            "∴ MK/PO = MN/PN ⟹ MK = MN · OP / NP.      … (i)",
            "∠KNO = ∠MNO − ∠MNK = ∠MNO − ∠PNO = ∠MNP, and ∠NKO = 180° − ∠NOP = ∠NMP ⟹ △KNO ~ △MNP.",
            "∴ KO/MP = NO/NP ⟹ KO = MP · ON / NP.      … (ii)",
            "(i) + (ii): MO = (MN · OP + MP · ON)/NP ⟹ MO · NP = MN · OP + MP · ON (proved)."],
           "MO · NP = MN · OP + MP · ON", "MO · NP = MN · OP + MP · ON")),
        ("গ", S(
           ["T, NP-এর মধ্যবিন্দু ⟹ NT = TP এবং NP = 2NT।",
            "T-কে মূলবিন্দু ধরে N ও P-এর অবস্থান ভেক্টর যথাক্রমে −d ও +d, যেখানে |d| = NT।",
            "MN² + MP² = |−d − m|² + |d − m|², যেখানে m = MT ভেক্টর।",
            "= (d² + 2d·m + m²) + (d² − 2d·m + m²) = 2m² + 2d²।",
            "∴ MN² + MP² = 2(MT² + NT²) (প্রমাণিত) — এটি মধ্যমার অ্যাপোলোনিয়াস উপপাদ্য।"],
           ["T is the midpoint of NP ⟹ NT = TP and NP = 2NT.",
            "Take T as origin; the position vectors of N and P are −d and +d with |d| = NT.",
            "MN² + MP² = |−d − m|² + |d − m|², where m is the vector MT.",
            "= (d² + 2d·m + m²) + (d² − 2d·m + m²) = 2m² + 2d².",
            "∴ MN² + MP² = 2(MT² + NT²) (proved) — Apollonius' theorem for the median."],
           "MN² + MP² = 2(MT² + NT²)", "MN² + MP² = 2(MT² + NT²)")),
    ]),
]


# --------------------------------------------------------------------------
# Chapter 5 — Equations.  Board CQs almost never use an equation as the
# stimulus, so the real board sub-questions on this topic are collected as a
# "(ক) অংশ" bank, each with its own provenance.
# --------------------------------------------------------------------------
BOARD_CQ[5] = [
    {
        "title": B("বোর্ড (ক) অংশ ১", "Board part (a) 1"),
        "source": B("ময়মনসিংহ বোর্ড ২০২৫ · সৃজনশীলের (ক) অংশ",
                    "Mymensingh Board 2025 · part (a) of a CQ"),
        "statement": B("x² − 5x + 2 = 0 একটি দ্বিঘাত সমীকরণ।",
                       "x² − 5x + 2 = 0 is a quadratic equation."),
        "parts": [P("ক", "২", "সমীকরণটির নিশ্চায়ক এবং মূলের প্রকৃতি নির্ণয় কর।",
                    "Find the discriminant and the nature of the roots.")],
        "part_solutions": [{"kind": "ক", **S(
            ["দেওয়া আছে, x² − 5x + 2 = 0; এখানে a = 1, b = −5, c = 2।",
             "নিশ্চায়ক D = b² − 4ac = 25 − 8 = 17।",
             "D > 0, তাই মূল দুইটি বাস্তব ও অসমান; 17 পূর্ণবর্গ নয়, তাই মূল দুইটি অমূলদ।",
             "∴ মূলের প্রকৃতি: বাস্তব, অসমান ও অমূলদ।"],
            ["Given x² − 5x + 2 = 0 with a = 1, b = −5, c = 2.",
             "Discriminant D = b² − 4ac = 25 − 8 = 17.",
             "D > 0, so the roots are real and unequal; 17 is not a perfect square, so they are irrational.",
             "∴ the roots are real, unequal and irrational."],
            "D = 17; বাস্তব, অসমান, অমূলদ", "D = 17; real, unequal, irrational")}],
    },
    {
        "title": B("বোর্ড (ক) অংশ ২", "Board part (a) 2"),
        "source": B("চট্টগ্রাম বোর্ড ২০২৫ · সৃজনশীলের (ক) অংশ",
                    "Chattogram Board 2025 · part (a) of a CQ"),
        "statement": B("2x² − x − 1 = 0 একটি দ্বিঘাত সমীকরণ।",
                       "2x² − x − 1 = 0 is a quadratic equation."),
        "parts": [P("ক", "২", "সমীকরণটির নিশ্চায়ক নির্ণয় কর।",
                    "Find the discriminant of the equation.")],
        "part_solutions": [{"kind": "ক", **S(
            ["দেওয়া আছে, 2x² − x − 1 = 0; এখানে a = 2, b = −1, c = −1।",
             "D = b² − 4ac = (−1)² − 4·2·(−1)।",
             "= 1 + 8 = 9।",
             "D = 9 > 0 ⟹ মূল দুইটি বাস্তব, অসমান ও মূলদ।"],
            ["Given 2x² − x − 1 = 0 with a = 2, b = −1, c = −1.",
             "D = b² − 4ac = (−1)² − 4·2·(−1).",
             "= 1 + 8 = 9.",
             "D = 9 > 0 ⟹ the roots are real, unequal and rational."],
            "D = 9", "D = 9")}],
    },
]

# --------------------------------------------------------------------------
# Chapter 7 — Infinite Series.  Cumilla Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[7] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "কুমিল্লা বোর্ড ২০২৫", "Cumilla Board 2025",
       "(i) 1 + (3x + 2)⁻¹ + (3x + 2)⁻² + (3x + 2)⁻³ + …… একটি অনন্ত গুণোত্তর ধারা।  (ii) 6 + 66 + 666 + ……",
       "(i) 1 + (3x + 2)⁻¹ + (3x + 2)⁻² + (3x + 2)⁻³ + … is an infinite geometric series.  (ii) 6 + 66 + 666 + …",
       [P("ক", "২", "2.3̇1̇ কে মূলদীয় ভগ্নাংশে প্রকাশ কর।",
          "Express 2.3131… as a rational fraction."),
        P("খ", "৪", "(ii) নং ধারার প্রথম n সংখ্যক পদের যোগফল নির্ণয় কর।",
          "Find the sum of the first n terms of series (ii)."),
        P("গ", "৪", "x এর উপর কী শর্ত আরোপ করলে (i) নং ধারার অসীমতক সমষ্টি থাকবে এবং সেই সমষ্টি নির্ণয় কর।",
          "Find the condition on x for which series (i) has a sum to infinity, and find that sum.")],
       [("ক", S(
           ["ধরি x = 2.313131…      … (i)",
            "100x = 231.313131…      … (ii)",
            "(ii) − (i): 99x = 229।",
            "∴ x = 229/99 (মূলদীয় ভগ্নাংশ)।"],
           ["Let x = 2.313131…      … (i)",
            "100x = 231.313131…      … (ii)",
            "(ii) − (i): 99x = 229.",
            "∴ x = 229/99, a rational fraction."],
           "229/99", "229/99")),
        ("খ", S(
           ["Sn = 6 + 66 + 666 + … n পদ = 6(1 + 11 + 111 + … n পদ)।",
            "1 + 11 + 111 + … = (1/9)[(10 − 1) + (10² − 1) + … + (10ⁿ − 1)]।",
            "= (1/9)[(10 + 10² + … + 10ⁿ) − n] = (1/9)[10(10ⁿ − 1)/9 − n]।",
            "∴ Sn = 6 × (1/9)[10(10ⁿ − 1)/9 − n] = (20/27)(10ⁿ − 1) − 2n/3।",
            "যাচাই (n = 1): (20/27)(9) − 2/3 = 20/3 − 2/3 = 6 ✓"],
           ["Sn = 6 + 66 + 666 + … (n terms) = 6(1 + 11 + 111 + … n terms).",
            "1 + 11 + 111 + … = (1/9)[(10 − 1) + (10² − 1) + … + (10ⁿ − 1)].",
            "= (1/9)[(10 + 10² + … + 10ⁿ) − n] = (1/9)[10(10ⁿ − 1)/9 − n].",
            "∴ Sn = 6 × (1/9)[10(10ⁿ − 1)/9 − n] = (20/27)(10ⁿ − 1) − 2n/3.",
            "Check (n = 1): (20/27)(9) − 2/3 = 20/3 − 2/3 = 6 ✓"],
           "Sn = (20/27)(10ⁿ − 1) − 2n/3",
           "Sn = (20/27)(10ⁿ − 1) − 2n/3")),
        ("গ", S(
           ["ধারার প্রথম পদ a = 1, সাধারণ অনুপাত r = 1/(3x + 2)।",
            "অসীমতক সমষ্টি থাকতে |r| < 1 হতে হবে ⟹ |3x + 2| > 1।",
            "⟹ 3x + 2 > 1 অথবা 3x + 2 < −1 ⟹ x > −1/3 অথবা x < −1।",
            "শর্ত: x ∈ (−∞, −1) ∪ (−1/3, ∞)।",
            "সমষ্টি S∞ = a/(1 − r) = 1/[1 − 1/(3x + 2)] = (3x + 2)/(3x + 1)।"],
           ["First term a = 1, common ratio r = 1/(3x + 2).",
            "A sum to infinity exists when |r| < 1 ⟹ |3x + 2| > 1.",
            "⟹ 3x + 2 > 1 or 3x + 2 < −1 ⟹ x > −1/3 or x < −1.",
            "Condition: x ∈ (−∞, −1) ∪ (−1/3, ∞).",
            "Sum S∞ = a/(1 − r) = 1/[1 − 1/(3x + 2)] = (3x + 2)/(3x + 1)."],
           "x < −1 বা x > −1/3; S∞ = (3x + 2)/(3x + 1)",
           "x < −1 or x > −1/3; S∞ = (3x + 2)/(3x + 1)")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 8 — Trigonometry.  Dhaka Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[8] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "ঢাকা বোর্ড ২০২৫", "Dhaka Board 2025",
       "A = sinθ − cosθ + 1, B = sinθ + cosθ − 1 এবং C = cosθ/(1 − sinθ)।",
       "A = sinθ − cosθ + 1, B = sinθ + cosθ − 1 and C = cosθ/(1 − sinθ).",
       [P("ক", "২", "cosec(−25π/6) এর মান নির্ণয় কর।", "Find the value of cosec(−25π/6)."),
        P("খ", "৪", "প্রমাণ কর যে, A/B = C।", "Prove that A/B = C."),
        P("গ", "৪", "A = 0 এবং 0 ≤ θ ≤ 2π হলে θ এর মান নির্ণয় কর।",
          "If A = 0 and 0 ≤ θ ≤ 2π, find θ.")],
       [("ক", S(
           ["cosec(−25π/6) = −cosec(25π/6) (cosec বিজোড় ফাংশন)।",
            "25π/6 = 4π + π/6, আর cosec-এর পর্যায় 2π ⟹ cosec(25π/6) = cosec(π/6) = 2।",
            "∴ cosec(−25π/6) = −2।"],
           ["cosec(−25π/6) = −cosec(25π/6) (cosec is odd).",
            "25π/6 = 4π + π/6 and cosec has period 2π ⟹ cosec(25π/6) = cosec(π/6) = 2.",
            "∴ cosec(−25π/6) = −2."],
           "−2", "−2")),
        ("খ", S(
           ["বামপক্ষ A/B-এর লব ও হরকে (1 − sinθ) দিয়ে গুণ করি।",
            "A(1 − sinθ) = (1 + sinθ − cosθ)(1 − sinθ) = (1 − sin²θ) − cosθ(1 − sinθ)।",
            "= cos²θ − cosθ + sinθcosθ = cosθ(cosθ − 1 + sinθ) = cosθ · B।",
            "∴ A(1 − sinθ) = cosθ · B ⟹ A/B = cosθ/(1 − sinθ) = C (প্রমাণিত)।"],
           ["Multiply numerator and denominator of A/B by (1 − sinθ).",
            "A(1 − sinθ) = (1 + sinθ − cosθ)(1 − sinθ) = (1 − sin²θ) − cosθ(1 − sinθ).",
            "= cos²θ − cosθ + sinθcosθ = cosθ(cosθ − 1 + sinθ) = cosθ · B.",
            "∴ A(1 − sinθ) = cosθ · B ⟹ A/B = cosθ/(1 − sinθ) = C (proved)."],
           "A/B = C", "A/B = C")),
        ("গ", S(
           ["A = 0 ⟹ sinθ − cosθ + 1 = 0 ⟹ sinθ + 1 = cosθ।",
            "উভয় পক্ষ বর্গ করে: sin²θ + 2sinθ + 1 = 1 − sin²θ।",
            "⟹ 2sin²θ + 2sinθ = 0 ⟹ sinθ(sinθ + 1) = 0।",
            "sinθ = 0 ⟹ θ = 0, π, 2π;  sinθ = −1 ⟹ θ = 3π/2 (0 ≤ θ ≤ 2π)।",
            "যাচাই θ = π: A = 0 − (−1) + 1 = 2 ≠ 0, তাই θ = π বর্জনীয়।",
            "∴ θ = 0, 3π/2, 2π।"],
           ["A = 0 ⟹ sinθ − cosθ + 1 = 0 ⟹ sinθ + 1 = cosθ.",
            "Squaring: sin²θ + 2sinθ + 1 = 1 − sin²θ.",
            "⟹ 2sin²θ + 2sinθ = 0 ⟹ sinθ(sinθ + 1) = 0.",
            "sinθ = 0 ⟹ θ = 0, π, 2π;  sinθ = −1 ⟹ θ = 3π/2 (0 ≤ θ ≤ 2π).",
            "Check θ = π: A = 0 − (−1) + 1 = 2 ≠ 0, so θ = π is rejected.",
            "∴ θ = 0, 3π/2, 2π."],
           "θ = 0, 3π/2, 2π", "θ = 0, 3π/2, 2π")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 9 — Exponential and Logarithmic Functions.  Rajshahi Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[9] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "রাজশাহী বোর্ড ২০২৫", "Rajshahi Board 2025",
       "(i) y = ln[(3 − x)/(3 + x)]  (ii) B = x + y + z।",
       "(i) y = ln[(3 − x)/(3 + x)]  (ii) B = x + y + z.",
       [P("ক", "২", "সমাধান কর: 5 · 125ˣ = 25ˣ⁺⁴।", "Solve: 5 · 125ˣ = 25ˣ⁺⁴."),
        P("খ", "৪", "যদি B = 0 হয়, তবে প্রমাণ কর যে, 1/(aʸ + a⁻ᶻ + 1) + 1/(aᶻ + a⁻ˣ + 1) + 1/(aˣ + a⁻ʸ + 1) = 1।",
          "If B = 0, prove that 1/(aʸ + a⁻ᶻ + 1) + 1/(aᶻ + a⁻ˣ + 1) + 1/(aˣ + a⁻ʸ + 1) = 1."),
        P("গ", "৪", "(i) নং ফাংশনের ডোমেন ও রেঞ্জ নির্ণয় কর।",
          "Find the domain and range of function (i).")],
       [("ক", S(
           ["5 · 125ˣ = 25ˣ⁺⁴ ⟹ 5¹ · (5³)ˣ = (5²)ˣ⁺⁴।",
            "⟹ 5^(1 + 3x) = 5^(2x + 8)।",
            "নিধান একই, তাই সূচক সমান: 1 + 3x = 2x + 8।",
            "∴ x = 7।"],
           ["5 · 125ˣ = 25ˣ⁺⁴ ⟹ 5¹ · (5³)ˣ = (5²)ˣ⁺⁴.",
            "⟹ 5^(1 + 3x) = 5^(2x + 8).",
            "Bases are equal, so exponents are equal: 1 + 3x = 2x + 8.",
            "∴ x = 7."],
           "x = 7", "x = 7")),
        ("খ", S(
           ["B = 0 ⟹ x + y + z = 0 ⟹ z = −x − y, অর্থাৎ a⁻ᶻ = a^(x + y)।",
            "প্রথম পদ: 1/(aʸ + a⁻ᶻ + 1) = 1/(aʸ + a^(x+y) + 1); লব-হরকে aᶻ দিয়ে গুণ করি।",
            "= aᶻ/(a^(y+z) + 1 + aᶻ) = aᶻ/(a⁻ˣ + 1 + aᶻ)   [∵ y + z = −x]।",
            "দ্বিতীয় পদ: 1/(aᶻ + a⁻ˣ + 1) — প্রথম পদের সাথে একই হর।",
            "তৃতীয় পদ: 1/(aˣ + a⁻ʸ + 1), লব-হরকে a⁻ˣ দিয়ে গুণ করি = a⁻ˣ/(1 + a⁻ˣ + aᶻ)।",
            "∴ যোগফল = (aᶻ + 1 + a⁻ˣ)/(a⁻ˣ + 1 + aᶻ) = 1 (প্রমাণিত)।"],
           ["B = 0 ⟹ x + y + z = 0 ⟹ z = −x − y, so a⁻ᶻ = a^(x+y).",
            "First term: 1/(aʸ + a⁻ᶻ + 1) = 1/(aʸ + a^(x+y) + 1); multiply above and below by aᶻ.",
            "= aᶻ/(a^(y+z) + 1 + aᶻ) = aᶻ/(a⁻ˣ + 1 + aᶻ)   [∵ y + z = −x].",
            "Second term: 1/(aᶻ + a⁻ˣ + 1) — the same denominator as the first term.",
            "Third term: 1/(aˣ + a⁻ʸ + 1); multiply above and below by a⁻ˣ = a⁻ˣ/(1 + a⁻ˣ + aᶻ).",
            "∴ sum = (aᶻ + 1 + a⁻ˣ)/(a⁻ˣ + 1 + aᶻ) = 1 (proved)."],
           "যোগফল = 1", "Sum = 1")),
        ("গ", S(
           ["ln সংজ্ঞায়িত হতে (3 − x)/(3 + x) > 0 চাই, আর হর শূন্য নয় ⟹ x ≠ −3।",
            "(3 − x)/(3 + x) > 0 ⟹ −3 < x < 3।",
            "∴ ডোমেন D_f = (−3, 3)।",
            "y = ln[(3 − x)/(3 + x)] ⟹ e^y = (3 − x)/(3 + x) ⟹ x = 3(1 − e^y)/(1 + e^y)।",
            "e^y > 0 বলে প্রতিটি বাস্তব y-এর জন্য x পাওয়া যায় ⟹ রেঞ্জ = R = (−∞, ∞)।"],
           ["ln is defined only if (3 − x)/(3 + x) > 0, and the denominator must not vanish ⟹ x ≠ −3.",
            "(3 − x)/(3 + x) > 0 ⟹ −3 < x < 3.",
            "∴ domain D_f = (−3, 3).",
            "y = ln[(3 − x)/(3 + x)] ⟹ e^y = (3 − x)/(3 + x) ⟹ x = 3(1 − e^y)/(1 + e^y).",
            "Since e^y > 0, every real y gives an x ⟹ range = R = (−∞, ∞)."],
           "ডোমেন (−3, 3); রেঞ্জ R", "Domain (−3, 3); range R")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 10 — Binomial Expansion.  Dinajpur Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[10] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "দিনাজপুর বোর্ড ২০২৫", "Dinajpur Board 2025",
       "(i) g(y) = 2y³/(1 − y³)।  (ii) B = (2 + x/5)ⁿ, যেখানে n ∈ N।",
       "(i) g(y) = 2y³/(1 − y³).  (ii) B = (2 + x/5)ⁿ, where n ∈ N.",
       [P("ক", "২", "n = 4 হলে প্যাসকেলের ত্রিভুজ ব্যবহার করে B-এর বিস্তৃতি নির্ণয় কর।",
          "For n = 4, expand B using Pascal's triangle."),
        P("খ", "৪", "B-এর বিস্তৃতিতে x⁸ ও x⁹ এর সহগ পরস্পর সমান হলে n এর মান নির্ণয় কর।",
          "If the coefficients of x⁸ and x⁹ in the expansion of B are equal, find n."),
        P("গ", "৪", "g(y) কে আংশিক ভগ্নাংশে প্রকাশ কর।",
          "Express g(y) in partial fractions.")],
       [("ক", S(
           ["প্যাসকেলের ত্রিভুজের ৪ নং সারি: 1, 4, 6, 4, 1।",
            "B = (2 + x/5)⁴ = 2⁴ + 4·2³(x/5) + 6·2²(x/5)² + 4·2(x/5)³ + (x/5)⁴।",
            "= 16 + 32x/5 + 24x²/25 + 8x³/125 + x⁴/625।"],
           ["Pascal's triangle, row 4: 1, 4, 6, 4, 1.",
            "B = (2 + x/5)⁴ = 2⁴ + 4·2³(x/5) + 6·2²(x/5)² + 4·2(x/5)³ + (x/5)⁴.",
            "= 16 + 32x/5 + 24x²/25 + 8x³/125 + x⁴/625."],
           "16 + 32x/5 + 24x²/25 + 8x³/125 + x⁴/625",
           "16 + 32x/5 + 24x²/25 + 8x³/125 + x⁴/625")),
        ("খ", S(
           ["সাধারণ পদ: T_(r+1) = C(n, r) · 2^(n−r) · (x/5)^r।",
            "x⁸ এর সহগ = C(n, 8)·2^(n−8)/5⁸; x⁹ এর সহগ = C(n, 9)·2^(n−9)/5⁹।",
            "সমান ধরে: C(n, 9)/C(n, 8) = (2^(n−8)/5⁸)·(5⁹/2^(n−9)) = 10।",
            "কিন্তু C(n, 9)/C(n, 8) = (n − 8)/9।",
            "∴ (n − 8)/9 = 10 ⟹ n = 98।"],
           ["General term: T_(r+1) = C(n, r) · 2^(n−r) · (x/5)^r.",
            "Coefficient of x⁸ = C(n, 8)·2^(n−8)/5⁸; of x⁹ = C(n, 9)·2^(n−9)/5⁹.",
            "Equating them: C(n, 9)/C(n, 8) = (2^(n−8)/5⁸)·(5⁹/2^(n−9)) = 10.",
            "But C(n, 9)/C(n, 8) = (n − 8)/9.",
            "∴ (n − 8)/9 = 10 ⟹ n = 98."],
           "n = 98", "n = 98")),
        ("গ", S(
           ["2y³ = −2(1 − y³) + 2 ⟹ g(y) = −2 + 2/(1 − y³)।",
            "1 − y³ = (1 − y)(1 + y + y²) ⟹ ধরি 2/[(1 − y)(1 + y + y²)] = A/(1 − y) + (By + C)/(1 + y + y²)।",
            "2 = A(1 + y + y²) + (By + C)(1 − y)।",
            "y = 1 ⟹ 2 = 3A ⟹ A = 2/3;  y² এর সহগ: A − B = 0 ⟹ B = 2/3;  ধ্রুবক: A + C = 2 ⟹ C = 4/3।",
            "∴ g(y) = −2 + (2/3)/(1 − y) + (2y + 4)/[3(1 + y + y²)]।"],
           ["2y³ = −2(1 − y³) + 2 ⟹ g(y) = −2 + 2/(1 − y³).",
            "1 − y³ = (1 − y)(1 + y + y²); let 2/[(1 − y)(1 + y + y²)] = A/(1 − y) + (By + C)/(1 + y + y²).",
            "2 = A(1 + y + y²) + (By + C)(1 − y).",
            "y = 1 ⟹ 2 = 3A ⟹ A = 2/3;  coefficient of y²: A − B = 0 ⟹ B = 2/3;  constant: A + C = 2 ⟹ C = 4/3.",
            "∴ g(y) = −2 + (2/3)/(1 − y) + (2y + 4)/[3(1 + y + y²)]."],
           "−2 + (2/3)/(1 − y) + (2y + 4)/[3(1 + y + y²)]",
           "−2 + (2/3)/(1 − y) + (2y + 4)/[3(1 + y + y²)]")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 11 — Coordinate Geometry.  Rajshahi Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[11] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "রাজশাহী বোর্ড ২০২৫", "Rajshahi Board 2025",
       "A(−3, 4), B(6, 4), C(5, −5) এবং D(−4, −5) একটি চতুর্ভুজের চারটি শীর্ষবিন্দু।",
       "A(−3, 4), B(6, 4), C(5, −5) and D(−4, −5) are the four vertices of a quadrilateral.",
       [P("ক", "২", "AC রেখার সমীকরণ নির্ণয় কর।", "Find the equation of the line AC."),
        P("খ", "৪", "ABCD চতুর্ভুজের প্রকৃতি নির্ণয় কর।",
          "Determine the nature of quadrilateral ABCD."),
        P("গ", "৪", "ABCD চতুর্ভুজের যে অংশ ৩য় চতুর্ভাগে অবস্থিত তার ক্ষেত্রফল নির্ণয় কর।",
          "Find the area of the part of ABCD that lies in the third quadrant.")],
       [("ক", S(
           ["AC-এর ঢাল m = (−5 − 4)/(5 + 3) = −9/8।",
            "A(−3, 4) বিন্দুগামী: y − 4 = (−9/8)(x + 3)।",
            "8y − 32 = −9x − 27 ⟹ 9x + 8y − 5 = 0।"],
           ["Slope of AC: m = (−5 − 4)/(5 + 3) = −9/8.",
            "Through A(−3, 4): y − 4 = (−9/8)(x + 3).",
            "8y − 32 = −9x − 27 ⟹ 9x + 8y − 5 = 0."],
           "9x + 8y − 5 = 0", "9x + 8y − 5 = 0")),
        ("খ", S(
           ["AB = (9, 0) ⟹ |AB| = 9;  DC = (9, 0) ⟹ |DC| = 9 এবং AB ∥ DC।",
            "একজোড়া বিপরীত বাহু সমান ও সমান্তরাল ⟹ ABCD সামান্তরিক।",
            "AD = (−1, −9) ⟹ |AD| = √82 ≠ 9, তাই রম্বস নয়।",
            "কর্ণ AC = √(8² + 9²) = √145, BD = √(10² + 9²) = √181; কর্ণ সমান নয়, তাই আয়তও নয়।",
            "∴ ABCD একটি সামান্তরিক (আয়ত/রম্বস/বর্গ নয়)।"],
           ["AB = (9, 0) ⟹ |AB| = 9;  DC = (9, 0) ⟹ |DC| = 9 and AB ∥ DC.",
            "One pair of opposite sides is equal and parallel ⟹ ABCD is a parallelogram.",
            "AD = (−1, −9) ⟹ |AD| = √82 ≠ 9, so it is not a rhombus.",
            "Diagonals AC = √(8² + 9²) = √145 and BD = √(10² + 9²) = √181 are unequal, so it is not a rectangle.",
            "∴ ABCD is a parallelogram (not a rectangle, rhombus or square)."],
           "সামান্তরিক", "Parallelogram")),
        ("গ", S(
           ["BC-এর সমীকরণ: ঢাল 9, y = 9x − 50; AD-এর সমীকরণ: y = 9x + 31; DC: y = −5।",
            "৩য় চতুর্ভাগের সীমা x ≤ 0 ও y ≤ 0; AD, x-অক্ষকে ছেদ করে x = −31/9 বিন্দুতে, DC, y-অক্ষকে ছেদ করে (0, −5) বিন্দুতে।",
            "৩য় চতুর্ভাগে ABCD-এর অংশ = D(−4, −5), E(0, −5), F(0, 0), G(−31/9, 0) শীর্ষবিশিষ্ট সমলম্ব।",
            "DE = 4 এবং GF = 31/9 সমান্তরাল, তাদের মধ্যবর্তী লম্ব দূরত্ব = 5।",
            "ক্ষেত্রফল = ½(4 + 31/9)·5 = ½·(67/9)·5 = 335/18 ≈ 18.61 বর্গ একক।"],
           ["BC: slope 9, y = 9x − 50; AD: y = 9x + 31; DC: y = −5.",
            "Third quadrant means x ≤ 0 and y ≤ 0; AD cuts the x-axis at x = −31/9 and DC cuts the y-axis at (0, −5).",
            "The part of ABCD in the third quadrant is the trapezium D(−4, −5), E(0, −5), F(0, 0), G(−31/9, 0).",
            "DE = 4 and GF = 31/9 are parallel; the distance between them is 5.",
            "Area = ½(4 + 31/9)·5 = ½·(67/9)·5 = 335/18 ≈ 18.61 square units."],
           "335/18 ≈ 18.61 বর্গ একক", "335/18 ≈ 18.61 sq units")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 12 — Planar Vectors.  Barishal Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[12] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "বরিশাল বোর্ড ২০২৫", "Barishal Board 2025",
       "D, E, P, Q, R, S যথাক্রমে AB, AC, DE, BD, BC এবং CE বাহুর মধ্যবিন্দু।",
       "D, E, P, Q, R, S are the midpoints of AB, AC, DE, BD, BC and CE respectively.",
       [P("ক", "২", "6 সে.মি. ব্যাসবিশিষ্ট একটি গোলকের পৃষ্ঠতলের ক্ষেত্রফল নির্ণয় কর।",
          "Find the surface area of a sphere of diameter 6 cm."),
        P("খ", "৪", "ভেক্টর পদ্ধতিতে প্রমাণ কর যে, PQRS একটি সামান্তরিক।",
          "Prove by vectors that PQRS is a parallelogram."),
        P("গ", "৪", "প্রমাণ কর যে, AR⃗ + BE⃗ + CD⃗ = 0⃗।",
          "Prove that AR⃗ + BE⃗ + CD⃗ = 0⃗.")],
       [("ক", S(
           ["ব্যাস 6 ⟹ ব্যাসার্ধ r = 3 সে.মি.।",
            "গোলকের পৃষ্ঠতল = 4πr² = 4π(3)²।",
            "= 36π বর্গ সে.মি. ≈ 113.10 বর্গ সে.মি.।"],
           ["Diameter 6 ⟹ radius r = 3 cm.",
            "Surface area = 4πr² = 4π(3)².",
            "= 36π cm² ≈ 113.10 cm²."],
           "36π বর্গ সে.মি.", "36π cm²")),
        ("খ", S(
           ["ধরি A, B, C-এর অবস্থান ভেক্টর a, b, c।",
            "D = (a + b)/2, E = (a + c)/2 ⟹ P = (D + E)/2 = (2a + b + c)/4।",
            "Q = (b + D)/2 = (a + 3b)/4;  R = (b + c)/2;  S = (c + E)/2 = (a + 3c)/4।",
            "PQ⃗ = Q − P = (−a + 2b − c)/4;  SR⃗ = R − S = (−a + 2b − c)/4।",
            "PQ⃗ = SR⃗ ⟹ PQ ∥ SR এবং PQ = SR ⟹ PQRS সামান্তরিক (প্রমাণিত)।"],
           ["Let a, b, c be the position vectors of A, B, C.",
            "D = (a + b)/2, E = (a + c)/2 ⟹ P = (D + E)/2 = (2a + b + c)/4.",
            "Q = (b + D)/2 = (a + 3b)/4;  R = (b + c)/2;  S = (c + E)/2 = (a + 3c)/4.",
            "PQ⃗ = Q − P = (−a + 2b − c)/4;  SR⃗ = R − S = (−a + 2b − c)/4.",
            "PQ⃗ = SR⃗ ⟹ PQ ∥ SR and PQ = SR ⟹ PQRS is a parallelogram (proved)."],
           "PQ⃗ = SR⃗ ⟹ সামান্তরিক", "PQ⃗ = SR⃗ ⟹ parallelogram")),
        ("গ", S(
           ["AR⃗ = R − A = (b + c)/2 − a।",
            "BE⃗ = E − B = (a + c)/2 − b।",
            "CD⃗ = D − C = (a + b)/2 − c।",
            "যোগফল = [(b + c) + (a + c) + (a + b)]/2 − (a + b + c)।",
            "= (2a + 2b + 2c)/2 − (a + b + c) = 0⃗ (প্রমাণিত)।"],
           ["AR⃗ = R − A = (b + c)/2 − a.",
            "BE⃗ = E − B = (a + c)/2 − b.",
            "CD⃗ = D − C = (a + b)/2 − c.",
            "Sum = [(b + c) + (a + c) + (a + b)]/2 − (a + b + c).",
            "= (2a + 2b + 2c)/2 − (a + b + c) = 0⃗ (proved)."],
           "0⃗", "0⃗")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 13 — Solid Geometry.  Cumilla Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[13] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "কুমিল্লা বোর্ড ২০২৫", "Cumilla Board 2025",
       "12 সে.মি., 16 সে.মি. এবং r সে.মি. ব্যাসবিশিষ্ট তিনটি কঠিন লোহার গোলক গলিয়ে 18 সে.মি. ব্যাসবিশিষ্ট একটি কঠিন গোলক তৈরি করা হলো, যা একটি সিলিন্ডার আকৃতির বাক্সে ঠিকভাবে এঁকে যায়।",
       "Three solid iron spheres of diameters 12 cm, 16 cm and r cm are melted into a sphere of diameter 18 cm that exactly fits inside a cylindrical box.",
       [P("ক", "২", "একটি সমবৃত্তভূমিক কোণকের উচ্চতা 7 সে.মি. এবং ভূমির ব্যাসার্ধ 4 সে.মি. হলে কোণকটির বক্রতলের ক্ষেত্রফল নির্ণয় কর।",
          "A cone has height 7 cm and base radius 4 cm; find its curved surface area."),
        P("খ", "৪", "r এর মান নির্ণয় কর।", "Find r."),
        P("গ", "৪", "বাক্সটির অনধিকৃত অংশের আয়তন নির্ণয় কর।",
          "Find the volume of the unoccupied part of the box.")],
       [("ক", S(
           ["কোণকের হেলানো উচ্চতা l = √(h² + r²) = √(7² + 4²) = √65 সে.মি.।",
            "বক্রতলের ক্ষেত্রফল = πrl = π·4·√65।",
            "= 4π√65 বর্গ সে.মি. ≈ 101.31 বর্গ সে.মি.।"],
           ["Slant height l = √(h² + r²) = √(7² + 4²) = √65 cm.",
            "Curved surface area = πrl = π·4·√65.",
            "= 4π√65 cm² ≈ 101.31 cm²."],
           "4π√65 ≈ 101.31 বর্গ সে.মি.", "4π√65 ≈ 101.31 cm²")),
        ("খ", S(
           ["গলানোর আগে-পরে আয়তন অপরিবর্তিত থাকে।",
            "(4/3)π(6³) + (4/3)π(8³) + (4/3)π(r/2)³ = (4/3)π(9³)।",
            "216 + 512 + (r/2)³ = 729 ⟹ (r/2)³ = 1।",
            "⟹ r/2 = 1 ⟹ r = 2 সে.মি.।"],
           ["Volume is conserved on melting.",
            "(4/3)π(6³) + (4/3)π(8³) + (4/3)π(r/2)³ = (4/3)π(9³).",
            "216 + 512 + (r/2)³ = 729 ⟹ (r/2)³ = 1.",
            "⟹ r/2 = 1 ⟹ r = 2 cm."],
           "r = 2 সে.মি.", "r = 2 cm")),
        ("গ", S(
           ["গোলকটি বাক্সে ঠিকভাবে বসে ⟹ বাক্সের ব্যাসার্ধ 9, উচ্চতা = ব্যাস = 18।",
            "বাক্সের আয়তন = πr²h = π(9²)(18) = 1458π ঘন সে.মি.।",
            "গোলকের আয়তন = (4/3)π(9³) = 972π ঘন সে.মি.।",
            "অনধিকৃত অংশ = 1458π − 972π = 486π ≈ 1526.81 ঘন সে.মি.।"],
           ["The sphere fits exactly ⟹ box radius 9, height = diameter 18.",
            "Box volume = πr²h = π(9²)(18) = 1458π cm³.",
            "Sphere volume = (4/3)π(9³) = 972π cm³.",
            "Unoccupied part = 1458π − 972π = 486π ≈ 1526.81 cm³."],
           "486π ≈ 1526.81 ঘন সে.মি.", "486π ≈ 1526.81 cm³")),
    ]),
]

# --------------------------------------------------------------------------
# Chapter 14 — Probability.  Rajshahi Board 2025.
# --------------------------------------------------------------------------
BOARD_CQ[14] = [
    cq("বোর্ড সৃজনশীল ১", "Board CQ 1",
       "রাজশাহী বোর্ড ২০২৫", "Rajshahi Board 2025",
       "একটি ঝুড়িতে 20টি কালো, 10টি সাদা এবং 12টি হলুদ বল আছে। দৈবভাবে ঝুড়ি হতে একটি বল নেওয়া হলো।",
       "A basket has 20 black, 10 white and 12 yellow balls; one ball is drawn at random.",
       [P("ক", "২", "একটি ছক্কা একবার নিক্ষেপ করা হলে বিজোড় অথবা মৌলিক সংখ্যা ওঠার সম্ভাবনা নির্ণয় কর।",
          "A die is thrown once; find the probability of an odd or a prime number."),
        P("খ", "৪", "বলটি হলুদ হওয়ার সম্ভাবনা এবং কালো না হওয়ার সম্ভাবনার পার্থক্য নির্ণয় কর।",
          "Find the difference between P(yellow) and P(not black)."),
        P("গ", "৪", "যদি প্রতিস্থাপন না করে পরপর তিনটি বল তোলা হয়, তবে সবগুলো বল সাদা হওয়ার সম্ভাবনা নির্ণয় কর।",
          "If three balls are drawn one after another without replacement, find the probability that all are white.")],
       [("ক", S(
           ["নমুনাক্ষেত্র S = {1, 2, 3, 4, 5, 6}, n(S) = 6।",
            "বিজোড় সংখ্যা A = {1, 3, 5}; মৌলিক সংখ্যা B = {2, 3, 5}।",
            "A ∪ B = {1, 2, 3, 5} ⟹ n(A ∪ B) = 4।",
            "∴ P(A ∪ B) = 4/6 = 2/3।"],
           ["Sample space S = {1, 2, 3, 4, 5, 6}, n(S) = 6.",
            "Odd numbers A = {1, 3, 5}; primes B = {2, 3, 5}.",
            "A ∪ B = {1, 2, 3, 5} ⟹ n(A ∪ B) = 4.",
            "∴ P(A ∪ B) = 4/6 = 2/3."],
           "2/3", "2/3")),
        ("খ", S(
           ["মোট বল = 20 + 10 + 12 = 42।",
            "P(হলুদ) = 12/42 = 2/7।",
            "P(কালো) = 20/42 ⟹ P(কালো নয়) = 1 − 20/42 = 22/42 = 11/21।",
            "পার্থক্য = 11/21 − 2/7 = 11/21 − 6/21 = 5/21।"],
           ["Total balls = 20 + 10 + 12 = 42.",
            "P(yellow) = 12/42 = 2/7.",
            "P(black) = 20/42 ⟹ P(not black) = 1 − 20/42 = 22/42 = 11/21.",
            "Difference = 11/21 − 2/7 = 11/21 − 6/21 = 5/21."],
           "5/21", "5/21")),
        ("গ", S(
           ["প্রতিস্থাপন ছাড়া পরপর তিনটি বল ⟹ ক্রমিক শর্তাধীন সম্ভাবনা।",
            "P(১ম সাদা) = 10/42;  P(২য় সাদা | ১ম সাদা) = 9/41;  P(৩য় সাদা) = 8/40।",
            "P(তিনটিই সাদা) = (10/42)(9/41)(8/40)।",
            "= 720/68880 = 3/287 ≈ 0.0105।"],
           ["Drawing three balls without replacement gives successive conditional probabilities.",
            "P(1st white) = 10/42;  P(2nd white | 1st white) = 9/41;  P(3rd white) = 8/40.",
            "P(all three white) = (10/42)(9/41)(8/40).",
            "= 720/68880 = 3/287 ≈ 0.0105."],
           "3/287 ≈ 0.0105", "3/287 ≈ 0.0105")),
    ]),
]

