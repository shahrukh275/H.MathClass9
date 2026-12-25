# -*- coding: utf-8 -*-
"""Chapter 7 — Infinite Series (অসীম ধারা). NCTB 2026, pp. 136-145 (BN) / 147-157 (EN)."""

CHAPTER = {
    "num": 7, "num_bn": "৭", "num_en": "7",
    "title": {"bn": "অসীম ধারা", "en": "Infinite Series"},
    "pages": {"bn": "১৩৬–১৪৫", "en": "147–157"},
    "objectives": {
        "bn": [
            "গুণোত্তর ধারা ও সাধারণ অনুপাত চিনতে পারবে।",
            "অসীম গুণোত্তর ধারার সমষ্টি S = a/(1−r) প্রয়োগ করতে পারবে।",
            "অভিসারী হওয়ার শর্ত |r| < 1 যাচাই করতে পারবে।",
            "আবর্তমান দশমিককে ভগ্নাংশে প্রকাশ করতে পারবে।",
        ],
        "en": [
            "Recognise a geometric series and its common ratio.",
            "Apply the infinite geometric sum S = a/(1−r).",
            "Check the convergence condition |r| < 1.",
            "Convert recurring decimals to fractions.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "গুণোত্তর ধারা", "en": "Geometric Series"},
            "points": {
                "bn": [
                    "গুণোত্তর ধারায় পরপর পদগুলোর অনুপাত ধ্রুবক = সাধারণ অনুপাত r।",
                    "n-তম পদ tₙ = arⁿ⁻¹।",
                    "প্রথম n পদের সমষ্টি Sₙ = a(1 − rⁿ)/(1 − r), r ≠ 1।",
                ],
                "en": [
                    "In a geometric series the ratio of consecutive terms is constant = common ratio r.",
                    "n-th term tₙ = arⁿ⁻¹.",
                    "Sum of first n terms Sₙ = a(1 − rⁿ)/(1 − r), r ≠ 1.",
                ],
            },
        },
        {
            "title": {"bn": "অসীম ধারার সমষ্টি", "en": "Sum to Infinity"},
            "points": {
                "bn": [
                    "|r| < 1 হলে ধারা অভিসারী এবং S∞ = a/(1 − r)।",
                    "|r| ≥ 1 হলে ধারা অপসারী, সীমাস্থ সমষ্টি নেই।",
                    "r ঋণাত্মক হলেও |r| < 1 হলে সমষ্টি বিদ্যমান।",
                ],
                "en": [
                    "If |r| < 1 the series converges and S∞ = a/(1 − r).",
                    "If |r| ≥ 1 the series diverges; no finite sum.",
                    "The sum exists even for negative r provided |r| < 1.",
                ],
            },
        },
        {
            "title": {"bn": "আবর্তমান দশমিক", "en": "Recurring Decimals"},
            "points": {
                "bn": [
                    "0.ababab… = ab/99; 0.abcabc… = abc/999।",
                    "সাধারণভাবে গুণোত্তর ধারা ধরে a ও r নির্ণয় করে S∞ = a/(1−r) ব্যবহার করি।",
                    "যেমন 0.121212… = 12/99 = 4/33।",
                ],
                "en": [
                    "0.ababab… = ab/99; 0.abcabc… = abc/999.",
                    "In general, treat as a GP, find a and r, then use S∞ = a/(1−r).",
                    "For example 0.121212… = 12/99 = 4/33.",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("n-তম পদ", "tₙ = arⁿ⁻¹"),
            ("প্রথম n পদ", "Sₙ = a(1 − rⁿ)/(1 − r)"),
            ("অসীম সমষ্টি", "S∞ = a/(1 − r), |r| < 1"),
            ("অভিসারী শর্ত", "|r| < 1"),
            ("দুই অঙ্ক পুনরাবৃত্তি", "0.abab… = ab/99"),
            ("তিন অঙ্ক পুনরাবৃত্তি", "0.abcabc… = abc/999"),
        ],
        "en": [
            ("n-th term", "tₙ = arⁿ⁻¹"),
            ("Sum of n terms", "Sₙ = a(1 − rⁿ)/(1 − r)"),
            ("Sum to infinity", "S∞ = a/(1 − r), |r| < 1"),
            ("Convergence", "|r| < 1"),
            ("Two-digit repeat", "0.abab… = ab/99"),
            ("Three-digit repeat", "0.abcabc… = abc/999"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {"bn": "সমষ্টি নির্ণয় কর: 1 + 1/2 + 1/4 + 1/8 + …", "en": "Find the sum: 1 + 1/2 + 1/4 + 1/8 + …"},
            "given": {"bn": "a = 1, r = 1/2", "en": "a = 1, r = 1/2"},
            "std": {"bn": {"steps": ["r = (1/2)/1 = 1/2, |r| < 1 তাই অভিসারী।", "S∞ = a/(1 − r) = 1/(1 − 1/2)।", "= 1/(1/2) = 2।"], "answer": "2"}, "en": {"steps": ["r = (1/2)/1 = 1/2, |r| < 1 so convergent.", "S∞ = a/(1 − r) = 1/(1 − 1/2).", "= 1/(1/2) = 2."], "answer": "2"}},
            "fast": {"bn": {"steps": ["S∞ = a/(1−r) সরাসরি: 1/(1/2)=2।"], "answer": "2"}, "en": {"steps": ["S∞ = a/(1−r) directly: 1/(1/2)=2."], "answer": "2"}},
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {"bn": "0.333…-কে ভগ্নাংশে প্রকাশ কর।", "en": "Express 0.333… as a fraction."},
            "std": {"bn": {"steps": ["0.333… = 0.3 + 0.03 + 0.003 + …", "a = 0.3, r = 0.1।", "S∞ = 0.3/(1 − 0.1) = 0.3/0.9 = 1/3।"], "answer": "1/3"}, "en": {"steps": ["0.333… = 0.3 + 0.03 + 0.003 + …", "a = 0.3, r = 0.1.", "S∞ = 0.3/(1 − 0.1) = 0.3/0.9 = 1/3."], "answer": "1/3"}},
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ৭.১ — প্রশ্ন ২", "en": "Exercise 7.1 — Q2"},
            "statement": {"bn": "0.121212…-কে ভগ্নাংশে প্রকাশ কর।", "en": "Express 0.121212… as a fraction."},
            "std": {"bn": {"steps": ["a = 0.12, r = 0.01।", "S∞ = 0.12/(1 − 0.01) = 0.12/0.99।", "= 12/99 = 4/33।"], "answer": "4/33"}, "en": {"steps": ["a = 0.12, r = 0.01.", "S∞ = 0.12/(1 − 0.01) = 0.12/0.99.", "= 12/99 = 4/33."], "answer": "4/33"}},
        },
        {
            "title": {"bn": "অনুশীলনী ৭.২ — প্রশ্ন ১", "en": "Exercise 7.2 — Q1"},
            "statement": {"bn": "সমষ্টি নির্ণয় কর: 8 + 4 + 2 + …", "en": "Find the sum: 8 + 4 + 2 + …"},
            "std": {"bn": {"steps": ["a = 8, r = 1/2।", "S∞ = 8/(1 − 1/2) = 8/(1/2) = 16।"], "answer": "16"}, "en": {"steps": ["a = 8, r = 1/2.", "S∞ = 8/(1 − 1/2) = 8/(1/2) = 16."], "answer": "16"}},
        },
    ],
    "mcqs": [
        {"title": {"bn": "MCQ ১", "en": "MCQ 1"}, "question": {"bn": "অসীম গুণোত্তর ধারা অভিসারী হয় যদি—", "en": "An infinite geometric series converges if:"}, "options": {"bn": ["ক) |r| > 1", "খ) |r| < 1", "গ) r = 1", "ঘ) r > 0"], "en": ["A) |r| > 1", "B) |r| < 1", "C) r = 1", "D) r > 0"]}, "answer": {"bn": "খ) |r| < 1", "en": "B) |r| < 1"}, "solve": {"bn": ["|r|<1 হলে rⁿ→0, সমষ্টি সীমাস্থ।"], "en": ["If |r|<1 then rⁿ→0 and the sum is finite."]}},
        {"title": {"bn": "MCQ ২", "en": "MCQ 2"}, "question": {"bn": "9 + 3 + 1 + …-এর সমষ্টি কত?", "en": "Sum of 9 + 3 + 1 + …?"}, "options": {"bn": ["ক) 12", "খ) 13", "গ) 13.5", "ঘ) 27"], "en": ["A) 12", "B) 13", "C) 13.5", "D) 27"]}, "answer": {"bn": "গ) 13.5", "en": "C) 13.5"}, "solve": {"bn": ["a=9, r=1/3 ⟹ S=9/(1−1/3)=9/(2/3)=13.5।"], "en": ["a=9, r=1/3 ⟹ S=9/(1−1/3)=9/(2/3)=13.5."]}},
        {"title": {"bn": "MCQ ৩", "en": "MCQ 3"}, "question": {"bn": "0.444… = কত?", "en": "0.444… = ?"}, "options": {"bn": ["ক) 4/9", "খ) 4/10", "গ) 44/99", "ঘ) 2/5"], "en": ["A) 4/9", "B) 4/10", "C) 44/99", "D) 2/5"]}, "answer": {"bn": "ক) 4/9", "en": "A) 4/9"}, "solve": {"bn": ["0.4/0.9 = 4/9।"], "en": ["0.4/0.9 = 4/9."]}},
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {"bn": "(ক) 6 + 2 + 2/3 + …-এর সাধারণ অনুপাত নির্ণয় কর। (খ) ধারাটির অসীম সমষ্টি নির্ণয় কর। (গ) 0.272727…-কে ভগ্নাংশে প্রকাশ কর।", "en": "(a) Find the common ratio of 6 + 2 + 2/3 + …. (b) Find its sum to infinity. (c) Express 0.272727… as a fraction."},
            "std": {
                "bn": {"steps": ["(ক) r = 2/6 = 1/3।", "(খ) S∞ = 6/(1 − 1/3) = 6/(2/3) = 9।", "(গ) 0.272727… = 27/99 = 3/11।"], "answer": "r=1/3; S=9; 3/11"},
                "en": {"steps": ["(a) r = 2/6 = 1/3.", "(b) S∞ = 6/(1 − 1/3) = 6/(2/3) = 9.", "(c) 0.272727… = 27/99 = 3/11."], "answer": "r=1/3; S=9; 3/11"},
            },
        },
    ],
    "alerts": {
        "bn": [("শর্তে:", "S∞ ব্যবহারের আগে অবশ্যই |r| < 1 যাচাই করো।"), ("আবর্তমান দশমিকে:", "কত অঙ্ক পুনরাবৃত্ত হচ্ছে দেখে 99/999 নির্বাচন করো।"), ("চিহ্নে:", "r ঋণাত্মক হলে 1−r বড় হয়, সমষ্টি ছোট হতে পারে।")],
        "en": [("Condition:", "Always check |r| < 1 before using S∞."), ("Recurring decimals:", "Count the repeating digits to choose 99/999."), ("Signs:", "If r is negative, 1−r is larger and the sum may be smaller.")],
    },
    "revision": {"bn": ["গুণোত্তর ধারা: tₙ=arⁿ⁻¹, Sₙ=a(1−rⁿ)/(1−r)।", "S∞=a/(1−r), |r|<1 হলে।", "আবর্তমান দশমিক = গুণোত্তর ধারা।", "0.abab…=ab/99।"], "en": ["GP: tₙ=arⁿ⁻¹, Sₙ=a(1−rⁿ)/(1−r).", "S∞=a/(1−r) when |r|<1.", "Recurring decimal = geometric series.", "0.abab…=ab/99."]},
    "stats": {"bn": ["মূল ধারণা: ৩ স্লাইড।", "সূত্র: ৬টি।", "উদাহরণ: ২টি।", "অনুশীলনী: ২টি।", "MCQ: ৩টি।", "CQ: ১টি।"], "en": ["Core concepts: 3 slides.", "Formulas: 6.", "Examples: 2.", "Exercises: 2.", "MCQs: 3.", "CQ: 1."]},
}
