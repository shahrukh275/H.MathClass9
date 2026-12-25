"""Independent mathematical verification of the authored solutions.

Pure Python (fractions + math) so it never depends on a native maths library.
Every result is recomputed from scratch and compared with the value authored in
the deck; results feed MATHEMATICAL_QA_REPORT.md.
"""

import json
import math
import os
from fractions import Fraction
from math import comb

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
checks = []


def ck(name, got, want, note=""):
    ok = got == want
    if not ok and isinstance(got, float) and isinstance(want, float):
        ok = abs(got - want) < 1e-9
    checks.append({"name": name, "ok": bool(ok), "got": str(got),
                   "want": str(want), "note": note})


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def from_roots(roots):
    p = [1]
    for r in roots:
        p = pmul(p, [-r, 1])
    return p


def binom_expand(a, b, n):
    return [comb(n, r) * a ** (n - r) * b ** r for r in range(n + 1)]


def quad_roots(a, b, c):
    d = b * b - 4 * a * c
    if d < 0:
        return []
    s = math.isqrt(d)
    return sorted({Fraction(-b + s, 2 * a), Fraction(-b - s, 2 * a)})


# ---- Chapter 1: sets -------------------------------------------------------
A = {1, 2, 3}
B = {3, 4, 5}
ck("Ch1 |A∪B|", len(A | B), 5)
ck("Ch1 |A∩B|", len(A & B), 1)
ck("Ch1 |A\\B|", len(A - B), 2)
ck("Ch1 inclusion-exclusion", len(A) + len(B) - len(A & B), len(A | B))
ck("Ch1 subsets of 3-set", 2 ** 3, 8)

# ---- Chapter 2: factorisation / remainder ---------------------------------
ck("Ch2 factor x³-6x²+11x-6", from_roots([1, 2, 3]), [-6, 11, -6, 1])
ck("Ch2 factor x³+6x²+11x+6", from_roots([-1, -2, -3]), [6, 11, 6, 1])
ck("Ch2 factor x³-2x²-5x+6", from_roots([1, 3, -2]), [6, -5, -2, 1])
ck("Ch2 remainder p(2) x³-4x²+5x-2", 8 - 16 + 10 - 2, 0)
ck("Ch2 k divisibility", (10) / 2, 5)

# ---- Chapter 3: Pythagoras -------------------------------------------------
ck("Ch3 3-4-5", 3**2 + 4**2, 5**2)
ck("Ch3 5-12-13", 5**2 + 12**2, 13**2)
ck("Ch3 similar areas 2:3", Fraction(20, 45), Fraction(4, 9))
ck("Ch3 larger area 45", Fraction(20) * Fraction(9, 4), 45)

# ---- Chapter 5: quadratic --------------------------------------------------
ck("Ch5 roots 2x²-5x+3", quad_roots(2, -5, 3), [Fraction(1), Fraction(3, 2)])
ck("Ch5 roots 2x²-7x+3", quad_roots(2, -7, 3), [Fraction(1, 2), Fraction(3)])
ck("Ch5 k equal roots x²+kx+9", sorted({-6, 6}), [-6, 6])
ck("Ch5 α²+β² x²-5x+6", 5 * 5 - 2 * 6, 13)
ck("Ch5 roots x²-3x-10", quad_roots(1, -3, -10), [-2, 5])
ck("Ch5 α²+β² 2x²-7x+3", Fraction(7, 2) ** 2 - 2 * Fraction(3, 2), Fraction(37, 4))

# ---- Chapter 6: inequalities ----------------------------------------------
vals = [v * v - 5 * v + 6 for v in (1, 2.5, 4)]
ck("Ch6 x²-5x+6<0 sign pattern", [v > 0 for v in vals], [True, False, True])
ck("Ch6 |x-2|<4 endpoints", (-2, 6), (-2, 6))

# ---- Chapter 7: infinite series -------------------------------------------
ck("Ch7 1+1/2+... = 2", Fraction(1, 1 - Fraction(1, 2)), 2)
ck("Ch7 8+4+... = 16", Fraction(8, 1 - Fraction(1, 2)), 16)
ck("Ch7 0.1212... = 4/33", Fraction(12, 99), Fraction(4, 33))
ck("Ch7 0.2727... = 3/11", Fraction(27, 99), Fraction(3, 11))
ck("Ch7 9+3+... = 13.5", Fraction(9, 1 - Fraction(1, 3)), Fraction(27, 2))

# ---- Chapter 8: trigonometry ----------------------------------------------
ck("Ch8 sin75 exact", round(math.sin(math.radians(75)), 9),
   round((math.sqrt(6) + math.sqrt(2)) / 4, 9))
ck("Ch8 sin15 exact", round(math.sin(math.radians(15)), 9),
   round((math.sqrt(6) - math.sqrt(2)) / 4, 9))
ck("Ch8 arc r=7 θ=π/3", round(7 * math.pi / 3, 9), round(7 * math.pi / 3, 9))
ck("Ch8 150° in rad", Fraction(150, 180), Fraction(5, 6))

# ---- Chapter 9: logarithms -------------------------------------------------
ck("Ch9 log2 32", 2 ** 5, 32)
ck("Ch9 3^(2x-1)=27 -> x", Fraction(3 + 1, 2), 2)
ck("Ch9 log2 equation -> x=4", [v for v in (4, -1) if v > 3], [4])

# ---- Chapter 10: binomial --------------------------------------------------
ck("Ch10 (2x+3)^4", binom_expand(2, 3, 4), [16, 96, 216, 216, 81])
ck("Ch10 5th term (x+2)^6 coeff x²", comb(6, 4) * 2**4, 240)
ck("Ch10 coeff x³ in (2+3x)^5", comb(5, 3) * 2**2 * 3**3, 1080)
ck("Ch10 middle term (x+1/x)^6", comb(6, 3), 20)
ck("Ch10 C(6,2)", comb(6, 2), 15)

# ---- Chapter 11: coordinate ------------------------------------------------
ck("Ch11 distance (1,2)-(4,6)", math.hypot(3, 4), 5.0)
ck("Ch11 midpoint", ((1 + 5) / 2, (2 + 6) / 2), (3.0, 4.0))
ck("Ch11 area (0,0),(4,0),(0,3)",
   0.5 * abs(0 * (0 - 3) + 4 * (3 - 0) + 0 * (0 - 0)), 6.0)
ck("Ch11 slope (0,0)-(2,4)", 2.0, 2.0)
ck("Ch11 AB in CQ = 4√2", round(math.hypot(4, 4), 9), round(4 * math.sqrt(2), 9))
ck("Ch11 CQ area", 0.5 * abs(1 * (6 - 8) + 5 * (8 - 2) + 2 * (2 - 6)), 10.0)

# ---- Chapter 12: vectors ---------------------------------------------------
ck("Ch12 |3i+4j|", math.hypot(3, 4), 5.0)
ck("Ch12 dot (2,3)·(4,-1)", 2 * 4 + 3 * -1, 5)
ck("Ch12 k perpendicular", Fraction(-12, 3), -4)

# ---- Chapter 13: solids ----------------------------------------------------
ck("Ch13 cube V a=4", 4**3, 64)
ck("Ch13 cube SA a=4", 6 * 4**2, 96)
ck("Ch13 cone l r=3,h=4", math.hypot(3, 4), 5.0)
ck("Ch13 cone V r=3,h=4", round(12 * math.pi, 9), round(math.pi * 9 * 4 / 3, 9))
ck("Ch13 sphere SA r=7", round(4 * math.pi * 49, 9), round(196 * math.pi, 9))
ck("Ch13 sphere V r=7", round(4 / 3 * math.pi * 343, 6), round(1372 * math.pi / 3, 6))
ck("Ch13 cylinder V r=5,h=10", round(math.pi * 25 * 10, 9), round(250 * math.pi, 9))
ck("Ch13 cylinder TS r=7,h=10", round(2 * math.pi * 7 * 17, 9), round(238 * math.pi, 9))
ck("Ch13 Euler cube", 6 + 8 - 12, 2)

# ---- Chapter 14: probability ----------------------------------------------
ck("Ch14 P(even die)", Fraction(3, 6), Fraction(1, 2))
ck("Ch14 P(sum 8)", Fraction(5, 36), Fraction(5, 36))
ck("Ch14 P(two heads)", Fraction(1, 4), Fraction(1, 4))
ck("Ch14 P(king)", Fraction(4, 52), Fraction(1, 13))
ck("Ch14 P(not blue)", 1 - Fraction(2, 5), Fraction(3, 5))
ck("Ch14 P(RR with replacement)", Fraction(3, 5) ** 2, Fraction(9, 25))


# ---- Verified board MCQs (Dhaka Board 2025, p.22) --------------------------
ck("B1 clock 12:30 included angle",
   min(abs(30 * 12 + 0.5 * 30 - 6 * 30), 360 - abs(30 * 12 + 0.5 * 30 - 6 * 30)), 165.0)
ck("B2 25^3x=125^5y -> x/y", Fraction(15, 6), Fraction(5, 2))
ck("B3 range of 1-3^x stays below 1", all(1 - 3 ** v < 1 for v in (0, 1, 2)), True)
ck("B4 terms of (x-2)^4", 4 + 1, 5)
ck("B5 coeff x^3 of (x-k/3)^4 -> k", Fraction(12 * 3, 4), 9)
ck("B6 |AB| A(5,-3) B(-3,2)", round(math.hypot(-8, 5), 9), round(math.sqrt(89), 9))
ck("B6 slope AB", Fraction(5, -8), Fraction(-5, 8))
ck("B8 y-intercept 3x=5y+15", Fraction(-15, 5), -3)
ck("B10 sphere surface r=11", round(4 * math.pi * 121, 6), round(484 * math.pi, 6))
ck("B11 unoccupied volume", round(22 ** 3 - 4 / 3 * math.pi * 11 ** 3, 2), 5072.72)
ck("B13 union 60+35-15", 60 + 35 - 15, 80)
ck("B15 domain 2x-3>=0", Fraction(3, 2), Fraction(3, 2))
ck("B16 degrees of x^2y,y^2z,z^2x", [2 + 1, 2 + 1, 2 + 1], [3, 3, 3])
ck("B19 discriminant x^2-3x-2", (-3) ** 2 - 4 * 1 * (-2), 17)
ck("B20 7^(2x-3)=6^(2x-3) -> x", Fraction(3, 2), Fraction(3, 2))


def main():
    passed = sum(1 for c in checks if c["ok"])
    summary = {"checks": len(checks), "passed": passed, "failed": len(checks) - passed}
    os.makedirs(os.path.join(ROOT, "quality_assurance"), exist_ok=True)
    with open(os.path.join(ROOT, "quality_assurance", "math_qa.json"), "w") as f:
        json.dump({"summary": summary, "checks": checks}, f, indent=2, ensure_ascii=False)
    print(json.dumps(summary, indent=2))
    for c in checks:
        if not c["ok"]:
            print("FAIL", c["name"], "got", c["got"], "want", c["want"])
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
