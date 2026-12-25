# -*- coding: utf-8 -*-
"""Chapter 1 — Set and Function (সেট ও ফাংশন). NCTB 2026 edition, pp. 1-37 (BN) / 1-40 (EN)."""

CHAPTER = {
    "num": 1,
    "num_bn": "১",
    "num_en": "1",
    "title": {"bn": "সেট ও ফাংশন", "en": "Set and Function"},
    "pages": {"bn": "১–৩৭", "en": "1–40"},
    "objectives": {
        "bn": [
            "সেট, উপাদান এবং সেট প্রকাশের তালিকা ও সেট-গঠন পদ্ধতি ব্যাখ্যা করতে পারবে।",
            "সসীম ও অসীম সেট, ফাঁকা সেট, সার্বিক সেট, উপসেট ও পাওয়ার সেট নির্ণয় করতে পারবে।",
            "সংযোগ, ছেদ, অন্তর ও পূরক নির্ণয় এবং ভেন চিত্রে প্রকাশ করতে পারবে।",
            "ডি মরগানের সূত্র যাচাই করতে পারবে।",
            "ক্রমজোড়, কার্তেসীয় গুণজল, অন্বয় ও ফাংশনের ডোমেন ও রেঞ্জ নির্ণয় করতে পারবে।",
            "এক-এক, সার্বিক ও বিপরীত ফাংশন চিনতে ও নির্ণয় করতে পারবে।",
        ],
        "en": [
            "Explain sets, elements and the tabular and set-builder methods of writing sets.",
            "Find finite/infinite, empty, universal, subset and power sets.",
            "Find union, intersection, difference and complement, and draw Venn diagrams.",
            "Verify De Morgan's laws.",
            "Find domain and range of ordered pairs, Cartesian products, relations and functions.",
            "Recognise and find one-one, onto and inverse functions.",
        ],
    },
    "concepts": [
        {
            "title": {"bn": "সেট ও প্রকাশ পদ্ধতি", "en": "Sets and Notation"},
            "points": {
                "bn": [
                    "সেট: সু-সংজ্ঞায়িত বস্তুর সমাবেশ। যেমন A = {1, 2, 3}।",
                    "তালিকা (tabular) পদ্ধতি: উপাদানগুলো সরাসরি লেখা হয় — B = {2, 4, 6}।",
                    "সেট-গঠন (set-builder) পদ্ধতি: শর্ত দিয়ে লেখা হয় — C = {x ∈ N : x < 5}।",
                    "উপাদান: x ∈ A; উপাদান নয়: x ∉ A। ফাঁকা সেট: ∅ বা {}।",
                    "উপসেট: A ⊆ B যদি A-এর প্রতিটি উপাদান B-তে থাকে।",
                    "সার্বিক সেট U: আলোচনার সব উপাদানের সেট।",
                ],
                "en": [
                    "A set is a well-defined collection of objects, e.g. A = {1, 2, 3}.",
                    "Tabular method: list elements directly — B = {2, 4, 6}.",
                    "Set-builder method: state a condition — C = {x ∈ N : x < 5}.",
                    "Element: x ∈ A; not an element: x ∉ A. Empty set: ∅ or {}.",
                    "Subset: A ⊆ B if every element of A lies in B.",
                    "Universal set U: the set of all elements under discussion.",
                ],
            },
        },
        {
            "title": {"bn": "সেটের প্রকার ও সংখ্যা", "en": "Kinds of Sets and Counting"},
            "points": {
                "bn": [
                    "সসীম সেট: উপাদান সংখ্যা নির্দিষ্ট (A = {1,2,3})। অসীম সেট: N, Z, R।",
                    "ফাঁকা সেট ∅-এর উপাদান নেই; একক সেটের একটিমাত্র উপাদান।",
                    "সমান সেট: উপাদান হুবহু এক; সমতুল্য সেট: উপাদান সংখ্যা সমান।",
                    "পাওয়ার সেট P(A): A-এর সব উপসেটের সেট। n উপাদানের জন্য উপসেট 2ⁿটি।",
                    "প্রকৃত উপসেটের সংখ্যা 2ⁿ − 1 (A নিজে বাদে)।",
                ],
                "en": [
                    "Finite set: fixed number of elements (A = {1,2,3}). Infinite: N, Z, R.",
                    "Empty set ∅ has no element; a singleton has exactly one element.",
                    "Equal sets have identical elements; equivalent sets have equal cardinality.",
                    "Power set P(A): the set of all subsets of A. For n elements there are 2ⁿ subsets.",
                    "The number of proper subsets is 2ⁿ − 1 (excluding A itself).",
                ],
            },
        },
        {
            "title": {"bn": "সেট প্রক্রিয়া ও ভেন চিত্র", "en": "Set Operations and Venn Diagrams"},
            "points": {
                "bn": [
                    "সংযোগ: A ∪ B = {x : x ∈ A অথবা x ∈ B}।",
                    "ছেদ: A ∩ B = {x : x ∈ A এবং x ∈ B}।",
                    "অন্তর: A \\ B = {x : x ∈ A এবং x ∉ B} = A ∩ B′।",
                    "পূরক: A′ = U \\ A।",
                    "সসীম সেটে: n(A ∪ B) = n(A) + n(B) − n(A ∩ B)।",
                ],
                "en": [
                    "Union: A ∪ B = {x : x ∈ A or x ∈ B}.",
                    "Intersection: A ∩ B = {x : x ∈ A and x ∈ B}.",
                    "Difference: A \\ B = {x : x ∈ A and x ∉ B} = A ∩ B′.",
                    "Complement: A′ = U \\ A.",
                    "For finite sets: n(A ∪ B) = n(A) + n(B) − n(A ∩ B).",
                ],
            },
        },
        {
            "title": {"bn": "ক্রমজোড়, অন্বয় ও ফাংশন", "en": "Ordered Pairs, Relations, Functions"},
            "points": {
                "bn": [
                    "ক্রমজোড় (x, y): (x, y) = (a, b) হলে x = a এবং y = b।",
                    "কার্তেসীয় গুণজল: A × B = {(x, y) : x ∈ A, y ∈ B}; n(A × B) = n(A)·n(B)।",
                    "অন্বয় R ⊆ A × B; ডোমেন = প্রথম উপাদানের সেট, রেঞ্জ = দ্বিতীয় উপাদানের সেট।",
                    "ফাংশন: A-এর প্রতিটি উপাদানের জন্য B-তে ঠিক একটি মান।",
                    "এক-এক: ভিন্ন x-এ ভিন্ন f(x)। সার্বিক: রেঞ্জ = কোডোমেন।",
                    "বিপরীত ফাংশন: y = f(x) থেকে x = f⁻¹(y)।",
                ],
                "en": [
                    "Ordered pair (x, y): (x, y) = (a, b) implies x = a and y = b.",
                    "Cartesian product: A × B = {(x, y) : x ∈ A, y ∈ B}; n(A × B) = n(A)·n(B).",
                    "Relation R ⊆ A × B; domain = set of first components, range = set of second components.",
                    "Function: each element of A gives exactly one value in B.",
                    "One-one: distinct x give distinct f(x). Onto: range = codomain.",
                    "Inverse: from y = f(x) solve x = f⁻¹(y).",
                ],
            },
        },
    ],
    "formulas": {
        "bn": [
            ("সংযোগ-ছেদ", "n(A ∪ B) = n(A) + n(B) − n(A ∩ B)"),
            ("তিন সেট", "n(A∪B∪C) = n(A)+n(B)+n(C) − n(A∩B) − n(B∩C) − n(C∩A) + n(A∩B∩C)"),
            ("পূরক", "n(A′) = n(U) − n(A)"),
            ("উপসেট সংখ্যা", "মোট উপসেট = 2ⁿ; প্রকৃত উপসেট = 2ⁿ − 1"),
            ("পাওয়ার সেট", "n(P(A)) = 2ⁿ, যেখানে n = n(A)"),
            ("কার্তেসীয় গুণজল", "n(A × B) = n(A) · n(B)"),
            ("অন্তর", "A \\ B = A ∩ B′"),
            ("ডি মরগান", "(A ∪ B)′ = A′ ∩ B′ ; (A ∩ B)′ = A′ ∪ B′"),
        ],
        "en": [
            ("Union–intersection", "n(A ∪ B) = n(A) + n(B) − n(A ∩ B)"),
            ("Three sets", "n(A∪B∪C) = n(A)+n(B)+n(C) − n(A∩B) − n(B∩C) − n(C∩A) + n(A∩B∩C)"),
            ("Complement", "n(A′) = n(U) − n(A)"),
            ("Subsets", "total subsets = 2ⁿ; proper subsets = 2ⁿ − 1"),
            ("Power set", "n(P(A)) = 2ⁿ, where n = n(A)"),
            ("Cartesian product", "n(A × B) = n(A) · n(B)"),
            ("Difference", "A \\ B = A ∩ B′"),
            ("De Morgan", "(A ∪ B)′ = A′ ∩ B′ ; (A ∩ B)′ = A′ ∪ B′"),
        ],
    },
    "examples": [
        {
            "title": {"bn": "উদাহরণ ১", "en": "Example 1"},
            "statement": {
                "bn": "A = {1, 2, 3} এবং B = {3, 4, 5} হলে A ∪ B, A ∩ B, A \\ B, B \\ A নির্ণয় কর এবং n(A ∪ B) = n(A) + n(B) − n(A ∩ B) যাচাই কর।",
                "en": "Given A = {1, 2, 3} and B = {3, 4, 5}, find A ∪ B, A ∩ B, A \\ B, B \\ A and verify n(A ∪ B) = n(A) + n(B) − n(A ∩ B).",
            },
            "given": {"bn": "A = {1, 2, 3}, B = {3, 4, 5}", "en": "A = {1, 2, 3}, B = {3, 4, 5}"},
            "ask": {"bn": "চারটি সেট ও সূত্র যাচাই", "en": "Four sets and verify the formula"},
            "std": {
                "bn": {
                    "steps": [
                        "A ∪ B = {1, 2, 3} ∪ {3, 4, 5} = {1, 2, 3, 4, 5}।",
                        "A ∩ B = {1, 2, 3} ∩ {3, 4, 5} = {3} (শুধু সাধারণ উপাদান)।",
                        "A \\ B = A থেকে B-তে থাকা উপাদান বাদ = {1, 2}।",
                        "B \\ A = {4, 5}।",
                        "n(A ∪ B) = 5; ডানপক্ষ = 3 + 3 − 1 = 5। উভয় পক্ষ সমান, সুতরাং সূত্রটি যাচাই হলো।",
                    ],
                    "answer": "n(A ∪ B) = 5, সূত্র যাচাইকৃত",
                },
                "en": {
                    "steps": [
                        "A ∪ B = {1, 2, 3} ∪ {3, 4, 5} = {1, 2, 3, 4, 5}.",
                        "A ∩ B = {1, 2, 3} ∩ {3, 4, 5} = {3} (common elements only).",
                        "A \\ B = remove from A what is in B = {1, 2}.",
                        "B \\ A = {4, 5}.",
                        "n(A ∪ B) = 5; RHS = 3 + 3 − 1 = 5. Both sides equal, so the formula is verified.",
                    ],
                    "answer": "n(A ∪ B) = 5, formula verified",
                },
            },
            "alt": {
                "bn": {
                    "steps": [
                        "ভেন চিত্রে A ও B-এর বৃত্ত আঁকি; সাধারণ অংশে 3, একক অংশে 1, 2 ও 4, 5 বসাই।",
                        "দুটি বৃত্তের ভেতরের সব সংখ্যা গণনা করলেই সংযোগ: 1, 2, 3, 4, 5।",
                        "সাধারণ অংশ মাত্র {3}, তাই ছেদ = {3}।",
                    ],
                    "answer": "ভেন চিত্র থেকে একই ফল",
                },
                "en": {
                    "steps": [
                        "Draw the Venn circles for A and B; place 3 in the overlap, 1, 2 and 4, 5 in the exclusive parts.",
                        "Every number inside the two circles is the union: 1, 2, 3, 4, 5.",
                        "The overlap holds only {3}, so the intersection is {3}.",
                    ],
                    "answer": "Same result from the Venn diagram",
                },
            },
            "fast": {
                "bn": {
                    "steps": [
                        "সংখ্যাগুলো সাজিয়ে একবার লিখি: 1, 2, 3 (A) এবং 3, 4, 5 (B)।",
                        "পুনরাবৃত্তি বাদ দিয়ে সব লেখা = সংযোগ; শুধু দুই জায়গায় থাকা = ছেদ।",
                        "n(A ∩ B) = 1, তাই n(A ∪ B) = 3 + 3 − 1 = 5।",
                    ],
                    "answer": "দ্রুত: 5",
                },
                "en": {
                    "steps": [
                        "List once: 1, 2, 3 (A) and 3, 4, 5 (B).",
                        "All distinct values = union; values in both = intersection.",
                        "n(A ∩ B) = 1, so n(A ∪ B) = 3 + 3 − 1 = 5.",
                    ],
                    "answer": "Quick: 5",
                },
            },
        },
        {
            "title": {"bn": "উদাহরণ ২", "en": "Example 2"},
            "statement": {
                "bn": "একটি শ্রেণিতে n(U) = 50, n(A) = 30, n(B) = 25 এবং n(A ∩ B) = 12। n(A ∪ B), n((A ∪ B)′) ও n(A \\ B) নির্ণয় কর।",
                "en": "In a class n(U) = 50, n(A) = 30, n(B) = 25 and n(A ∩ B) = 12. Find n(A ∪ B), n((A ∪ B)′) and n(A \\ B).",
            },
            "given": {"bn": "n(U)=50, n(A)=30, n(B)=25, n(A∩B)=12", "en": "n(U)=50, n(A)=30, n(B)=25, n(A∩B)=12"},
            "ask": {"bn": "n(A∪B), n((A∪B)′), n(A\\B)", "en": "n(A∪B), n((A∪B)′), n(A\\B)"},
            "std": {
                "bn": {
                    "steps": [
                        "n(A ∪ B) = n(A) + n(B) − n(A ∩ B) = 30 + 25 − 12 = 43।",
                        "n((A ∪ B)′) = n(U) − n(A ∪ B) = 50 − 43 = 7।",
                        "n(A \\ B) = n(A) − n(A ∩ B) = 30 − 12 = 18।",
                    ],
                    "answer": "43, 7, 18",
                },
                "en": {
                    "steps": [
                        "n(A ∪ B) = n(A) + n(B) − n(A ∩ B) = 30 + 25 − 12 = 43.",
                        "n((A ∪ B)′) = n(U) − n(A ∪ B) = 50 − 43 = 7.",
                        "n(A \\ B) = n(A) − n(A ∩ B) = 30 − 12 = 18.",
                    ],
                    "answer": "43, 7, 18",
                },
            },
            "fast": {
                "bn": {
                    "steps": [
                        "মূল সূত্রটি মনে রাখি: সংযোগ = যোগফল − ছেদ।",
                        "পূরক = সার্বিক − সংযোগ।",
                        "অন্তর A\\B = A − ছেদ। এক লাইনে: 43, 7, 18।",
                    ],
                    "answer": "43, 7, 18",
                },
                "en": {
                    "steps": [
                        "Remember: union = sum − intersection.",
                        "Complement = universal − union.",
                        "Difference A\\B = A − intersection. One line gives 43, 7, 18.",
                    ],
                    "answer": "43, 7, 18",
                },
            },
        },
        {
            "title": {"bn": "উদাহরণ ৩", "en": "Example 3"},
            "statement": {
                "bn": "f(x) = x² − 3x + 2 হলে f(0), f(2), f(−1) এবং f(a + 1) নির্ণয় কর।",
                "en": "If f(x) = x² − 3x + 2, find f(0), f(2), f(−1) and f(a + 1).",
            },
            "given": {"bn": "f(x) = x² − 3x + 2", "en": "f(x) = x² − 3x + 2"},
            "ask": {"bn": "চারটি মান", "en": "Four values"},
            "std": {
                "bn": {
                    "steps": [
                        "f(0) = 0² − 3·0 + 2 = 2।",
                        "f(2) = 2² − 3·2 + 2 = 4 − 6 + 2 = 0।",
                        "f(−1) = (−1)² − 3(−1) + 2 = 1 + 3 + 2 = 6।",
                        "f(a + 1) = (a + 1)² − 3(a + 1) + 2।",
                        "= a² + 2a + 1 − 3a − 3 + 2 = a² − a।",
                    ],
                    "answer": "f(0)=2, f(2)=0, f(−1)=6, f(a+1)=a²−a",
                },
                "en": {
                    "steps": [
                        "f(0) = 0² − 3·0 + 2 = 2.",
                        "f(2) = 2² − 3·2 + 2 = 4 − 6 + 2 = 0.",
                        "f(−1) = (−1)² − 3(−1) + 2 = 1 + 3 + 2 = 6.",
                        "f(a + 1) = (a + 1)² − 3(a + 1) + 2.",
                        "= a² + 2a + 1 − 3a − 3 + 2 = a² − a.",
                    ],
                    "answer": "f(0)=2, f(2)=0, f(−1)=6, f(a+1)=a²−a",
                },
            },
        },
    ],
    "exercises": [
        {
            "title": {"bn": "অনুশীলনী ১.১ — প্রশ্ন ১", "en": "Exercise 1.1 — Q1"},
            "statement": {
                "bn": "A = {2, 3, 5, 7} (১০-এর কম মৌলিক সংখ্যা) এবং B = {2, 4, 6, 8} হলে A ∪ B, A ∩ B, A \\ B ও B \\ A নির্ণয় কর।",
                "en": "A = {2, 3, 5, 7} (primes below 10) and B = {2, 4, 6, 8}. Find A ∪ B, A ∩ B, A \\ B and B \\ A.",
            },
            "std": {
                "bn": {
                    "steps": [
                        "A ∪ B = {2, 3, 4, 5, 6, 7, 8} (সব ভিন্ন উপাদান)।",
                        "A ∩ B = {2} (শুধু সাধারণ উপাদান)।",
                        "A \\ B = {3, 5, 7}।",
                        "B \\ A = {4, 6, 8}।",
                    ],
                    "answer": "A∪B={2,3,4,5,6,7,8}, A∩B={2}",
                },
                "en": {
                    "steps": [
                        "A ∪ B = {2, 3, 4, 5, 6, 7, 8} (all distinct elements).",
                        "A ∩ B = {2} (common only).",
                        "A \\ B = {3, 5, 7}.",
                        "B \\ A = {4, 6, 8}.",
                    ],
                    "answer": "A∪B={2,3,4,5,6,7,8}, A∩B={2}",
                },
            },
            "fast": {
                "bn": {
                    "steps": ["মৌলিক সংখ্যা: 2,3,5,7; জোড় সংখ্যা: 2,4,6,8। সাধারণ = 2।", "বাকিটা সরাসরি লিখি।"],
                    "answer": "A∩B={2}",
                },
                "en": {
                    "steps": ["Primes: 2,3,5,7; evens: 2,4,6,8. Common = 2.", "Write the rest directly."],
                    "answer": "A∩B={2}",
                },
            },
        },
        {
            "title": {"bn": "অনুশীলনী ১.১ — প্রশ্ন ৫", "en": "Exercise 1.1 — Q5"},
            "statement": {
                "bn": "n(U) = 60, n(A) = 35, n(B) = 28, n(A ∩ B) = 10 হলে n(A ∪ B) এবং n((A ∪ B)′) নির্ণয় কর।",
                "en": "If n(U)=60, n(A)=35, n(B)=28 and n(A∩B)=10, find n(A∪B) and n((A∪B)′).",
            },
            "std": {
                "bn": {
                    "steps": [
                        "n(A ∪ B) = 35 + 28 − 10 = 53।",
                        "n((A ∪ B)′) = n(U) − n(A ∪ B) = 60 − 53 = 7।",
                    ],
                    "answer": "n(A∪B)=53, n((A∪B)′)=7",
                },
                "en": {
                    "steps": [
                        "n(A ∪ B) = 35 + 28 − 10 = 53.",
                        "n((A ∪ B)′) = n(U) − n(A ∪ B) = 60 − 53 = 7.",
                    ],
                    "answer": "n(A∪B)=53, n((A∪B)′)=7",
                },
            },
        },
        {
            "title": {"bn": "অনুশীলনী ১.২ — প্রশ্ন ৪", "en": "Exercise 1.2 — Q4"},
            "statement": {
                "bn": "f(x) = 2x + 1 হলে f⁻¹(x) নির্ণয় কর।",
                "en": "If f(x) = 2x + 1, find f⁻¹(x).",
            },
            "std": {
                "bn": {
                    "steps": [
                        "ধরি y = f(x) = 2x + 1।",
                        "x-এর জন্য সমাধান: 2x = y − 1 ⟹ x = (y − 1)/2।",
                        "x-কে y দিয়ে এবং y-কে x দিয়ে লেখি: f⁻¹(x) = (x − 1)/2।",
                    ],
                    "answer": "f⁻¹(x) = (x − 1)/2",
                },
                "en": {
                    "steps": [
                        "Let y = f(x) = 2x + 1.",
                        "Solve for x: 2x = y − 1 ⟹ x = (y − 1)/2.",
                        "Swap the roles: f⁻¹(x) = (x − 1)/2.",
                    ],
                    "answer": "f⁻¹(x) = (x − 1)/2",
                },
            },
        },
        {
            "title": {"bn": "অনুশীলনী ১.২ — প্রশ্ন ৭", "en": "Exercise 1.2 — Q7"},
            "statement": {
                "bn": "f(x) = 1/(x − 3) ফাংশনের ডোমেন নির্ণয় কর।",
                "en": "Find the domain of f(x) = 1/(x − 3).",
            },
            "std": {
                "bn": {
                    "steps": [
                        "হর শূন্য হতে পারবে না, তাই x − 3 ≠ 0 ⟹ x ≠ 3।",
                        "অতএব ডোমেন = R \\ {3}।",
                    ],
                    "answer": "ডোমেন = R \\ {3}",
                },
                "en": {
                    "steps": [
                        "The denominator cannot be zero, so x − 3 ≠ 0 ⟹ x ≠ 3.",
                        "Hence domain = R \\ {3}.",
                    ],
                    "answer": "Domain = R \\ {3}",
                },
            },
        },
    ],
    "mcqs": [
        {
            "title": {"bn": "MCQ ১", "en": "MCQ 1"},
            "question": {"bn": "A = {1, 2, 3} হলে A-এর উপসেটের সংখ্যা কত?", "en": "If A = {1, 2, 3}, how many subsets does A have?"},
            "options": {"bn": ["ক) 6", "খ) 8", "গ) 9", "ঘ) 4"], "en": ["A) 6", "B) 8", "C) 9", "D) 4"]},
            "answer": {"bn": "খ) 8", "en": "B) 8"},
            "solve": {
                "bn": ["মোট উপসেট = 2ⁿ, এখানে n = 3।", "2³ = 8।"],
                "en": ["Total subsets = 2ⁿ, here n = 3.", "2³ = 8."],
            },
        },
        {
            "title": {"bn": "MCQ ২", "en": "MCQ 2"},
            "question": {"bn": "n(A) = 4 হলে n(P(A)) কত?", "en": "If n(A) = 4, what is n(P(A))?"},
            "options": {"bn": ["ক) 8", "খ) 16", "গ) 4", "ঘ) 2"], "en": ["A) 8", "B) 16", "C) 4", "D) 2"]},
            "answer": {"bn": "খ) 16", "en": "B) 16"},
            "solve": {
                "bn": ["n(P(A)) = 2^{n(A)} = 2⁴ = 16।"],
                "en": ["n(P(A)) = 2^{n(A)} = 2⁴ = 16."],
            },
        },
        {
            "title": {"bn": "MCQ ৩", "en": "MCQ 3"},
            "question": {"bn": "f(x) = x² + 1 হলে f(−2) = কত?", "en": "If f(x) = x² + 1, then f(−2) = ?"},
            "options": {"bn": ["ক) 5", "খ) 3", "গ) −3", "ঘ) 4"], "en": ["A) 5", "B) 3", "C) −3", "D) 4"]},
            "answer": {"bn": "ক) 5", "en": "A) 5"},
            "solve": {
                "bn": ["f(−2) = (−2)² + 1 = 4 + 1 = 5।"],
                "en": ["f(−2) = (−2)² + 1 = 4 + 1 = 5."],
            },
        },
        {
            "title": {"bn": "MCQ ৪", "en": "MCQ 4"},
            "question": {"bn": "(A ∪ B)′ = ?", "en": "(A ∪ B)′ = ?"},
            "options": {"bn": ["ক) A′ ∪ B′", "খ) A′ ∩ B′", "গ) A ∩ B", "ঘ) A ∪ B"],
            "en": ["A) A′ ∪ B′", "B) A′ ∩ B′", "C) A ∩ B", "D) A ∪ B"]},
            "answer": {"bn": "খ) A′ ∩ B′", "en": "B) A′ ∩ B′"},
            "solve": {
                "bn": ["ডি মরগানের সূত্র: (A ∪ B)′ = A′ ∩ B′।"],
                "en": ["De Morgan's law: (A ∪ B)′ = A′ ∩ B′."],
            },
        },
    ],
    "cqs": [
        {
            "title": {"bn": "সৃজনশীল প্রশ্ন ১", "en": "Creative Question 1"},
            "statement": {
                "bn": "U = {1,2,…,10}, A = {1,2,3,4,5}, B = {4,5,6,7}। (ক) A ∩ B নির্ণয় কর। (খ) দেখাও যে, n(A ∪ B) = n(A) + n(B) − n(A ∩ B)। (গ) (A \\ B) ∪ (B \\ A) নির্ণয় কর।",
                "en": "U={1,2,…,10}, A={1,2,3,4,5}, B={4,5,6,7}. (a) Find A∩B. (b) Show n(A∪B)=n(A)+n(B)−n(A∩B). (c) Find (A\\B)∪(B\\A).",
            },
            "std": {
                "bn": {
                    "steps": [
                        "(ক) A ∩ B = {4, 5}।",
                        "(খ) A ∪ B = {1,2,3,4,5,6,7}, n(A∪B) = 7। ডানপক্ষ = 5 + 4 − 2 = 7। উভয় পক্ষ সমান, সুতরাং প্রমাণিত।",
                        "(গ) A \\ B = {1,2,3}, B \\ A = {6,7}; সংযোগ = {1,2,3,6,7}।",
                    ],
                    "answer": "A∩B={4,5}; (A\\B)∪(B\\A)={1,2,3,6,7}",
                },
                "en": {
                    "steps": [
                        "(a) A ∩ B = {4, 5}.",
                        "(b) A ∪ B = {1,2,3,4,5,6,7}, n(A∪B) = 7. RHS = 5 + 4 − 2 = 7. Equal, hence proved.",
                        "(c) A \\ B = {1,2,3}, B \\ A = {6,7}; union = {1,2,3,6,7}.",
                    ],
                    "answer": "A∩B={4,5}; (A\\B)∪(B\\A)={1,2,3,6,7}",
                },
            },
        },
    ],
    "alerts": {
        "bn": [
            ("উপসেট বনাম প্রকৃত উপসেট:", "2ⁿ-কে 2n লেখা ভুল; প্রকৃত উপসেট = 2ⁿ − 1।"),
            ("ছেদ গণনায়:", "A ∩ B-এর সাধারণ উপাদান যেন দুইবার না যোগ হয়; জন্যই n(A∩B) বিয়োগ।"),
            ("পূরকে:", "n(A′) নির্ণয়ে সার্বিক সেট U ব্যবহার না করলে উত্তর ভুল হয়।"),
            ("ডোমেনে:", "হর শূন্য বা বর্গমূলের ভেতরে ঋণাত্মক মান বাদ দিতে ভুলো না।"),
            ("এক-এক বনাম সার্বিক:", "দুটোকে গুলিয়ে ফেলা সাধারণ ভুল; সংজ্ঞা আলাদা করে মনে রাখো।"),
        ],
        "en": [
            ("Subset vs proper subset:", "Writing 2ⁿ as 2n is wrong; proper subsets = 2ⁿ − 1."),
            ("Intersection:", "Do not double-count the overlap; that is why n(A∩B) is subtracted."),
            ("Complement:", "Using anything other than the universal set U gives a wrong n(A′)."),
            ("Domain:", "Exclude values that make a denominator zero or a square root negative."),
            ("One-one vs onto:", "A very common mix-up; memorise the two definitions separately."),
        ],
    },
    "revision": {
        "bn": [
            "সেট প্রকাশ: তালিকা ও সেট-গঠন; উপাদান ∈, উপসেট ⊆, ফাঁকা ∅।",
            "n উপাদান: উপসেট 2ⁿ, প্রকৃত উপসেট 2ⁿ − 1, n(P(A)) = 2ⁿ।",
            "n(A ∪ B) = n(A) + n(B) − n(A ∩ B); n(A′) = n(U) − n(A)।",
            "A \\ B = A ∩ B′; ডি মরগানের দুই সূত্র মুখস্থ রাখো।",
            "ফাংশনে প্রতিটি x-এর জন্য একটিই মান; ডোমেন-রেঞ্জ সতর্কে নির্ণয় করো।",
            "বিপরীত ফাংশন: y = f(x) ⟹ x = f⁻¹(y)।",
        ],
        "en": [
            "Set notation: tabular and set-builder; ∈, ⊆, empty set ∅.",
            "For n elements: subsets 2ⁿ, proper subsets 2ⁿ − 1, n(P(A)) = 2ⁿ.",
            "n(A ∪ B) = n(A) + n(B) − n(A ∩ B); n(A′) = n(U) − n(A).",
            "A \\ B = A ∩ B′; memorise both De Morgan laws.",
            "A function gives one value per x; find domain and range carefully.",
            "Inverse: y = f(x) ⟹ x = f⁻¹(y).",
        ],
    },
    "stats": {
        "bn": [
            "মূল ধারণা: ৪টি স্লাইড (সেট, প্রকার, প্রক্রিয়া, ফাংশন)।",
            "সূত্র সংকলন: ৮টি সূত্র সারণিসহ।",
            "সমাধানসহ উদাহরণ: ৩টি, প্রতিটিতে প্রচলিত + বিকল্প/দ্রুত পদ্ধতি।",
            "অনুশীলনীর সমাধান: ৪টি প্রশ্ন, ধাপে ধাপে।",
            "বহুনির্বাচনি: ৪টি (উত্তর লুকানো, ক্লিকে প্রকাশ)।",
            "সৃজনশীল: ১টি তিন অংশের সমাধানসহ।",
            "প্রতিটি সমাধান লাইন-বাই-লাইন অ্যানিমেটেড।",
        ],
        "en": [
            "Core concepts: 4 slides (sets, kinds, operations, functions).",
            "Formula summary: 8 formulas in a table.",
            "Worked examples: 3, each with standard + alternative/fast methods.",
            "Exercise solutions: 4 questions, step by step.",
            "MCQ: 4 (answers hidden, revealed on click).",
            "Creative question: 1 with a three-part solution.",
            "Every solution is animated line by line.",
        ],
    },
}
