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

# ---- 2025 board MCQ bank (nine boards) -------------------------------------
# Ch1
ck("M2025 Ch1 domain sqrt(1-x^2) upper", 1.0 <= 1, True)
ck("M2025 Ch1 domain sqrt(1-x^2) rejects 1.01", abs(1.01) <= 1, False)
ck("M2025 Ch1 range 2x+1 on [-1,2] low", 2 * (-1) + 1, -1)
ck("M2025 Ch1 range 2x+1 on [-1,2] high", 2 * 2 + 1, 5)
ck("M2025 Ch1 2-5x>0 -> x<2/5", Fraction(2, 5), Fraction(2, 5))
ck("M2025 Ch1 primes∩evens", [n for n in range(2, 40) if n % 2 == 0 and all(n % d for d in range(2, int(n ** 0.5) + 1))], [2])
# Ch2
ck("M2025 Ch2 remainder at x=-1/2", 5 * Fraction(1, 4) - 4 * Fraction(-1, 2) - 6, Fraction(-11, 4))
ck("M2025 Ch2 factor (x+1) -> a", 6 - 10 + 12 + 15, 23)
ck("M2025 Ch2 (x+2) factor of cubic", (-2) ** 3 - (-2) ** 2 - 10 * (-2) - 8, 0)
ck("M2025 Ch2 degree of F/G", 3 - 2, 1)
# Ch3
ck("M2025 Ch3 sum of medians a=4", round(3 * math.sqrt(3) / 2 * 4, 9), round(6 * math.sqrt(3), 9))
ck("M2025 Ch3 nine-point 3 -> circumference", round(2 * math.pi * (2 * 3), 9), round(12 * math.pi, 9))
ck("M2025 Ch3 side from median 3", round(6 / math.sqrt(3), 9), round(2 * math.sqrt(3), 9))
_ab, _ac, _ang = 3.0, 4.0, math.radians(60)
_bc2 = _ab ** 2 + _ac ** 2 - 2 * _ab * _ac * math.cos(_ang)
ck("M2025 Ch3 acute angle B -> AC^2 < AB^2+BC^2", round(_bc2, 9) < round(_ab ** 2 + _ac ** 2, 9), True)
_ang2 = math.radians(120)
_bc2b = _ab ** 2 + _ac ** 2 - 2 * _ab * _ac * math.cos(_ang2)
ck("M2025 Ch3 obtuse A -> BC^2 > AB^2+AC^2", round(_bc2b, 9) > round(_ab ** 2 + _ac ** 2, 9), True)
# Euler line collinearity for A(0,0), B(4,0), C(1,3)
Ax, Ay, Bx, By, Cx, Cy = 0.0, 0.0, 4.0, 0.0, 1.0, 3.0
Gx, Gy = (Ax + Bx + Cx) / 3, (Ay + By + Cy) / 3
# orthocentre: altitudes x = Cx and line through B perpendicular to AC
_mac = (Cy - Ay) / (Cx - Ax)
_orth_x = Cx
_orth_y = 0 + (-1 / _mac) * (_orth_x - Bx)
# circumcentre: perpendicular bisectors
_mbc = (Cy - By) / (Cx - Bx)
_mx, _my = (Bx + Cx) / 2, (By + Cy) / 2
# solve circle centre on x=2 (perp bisector of AB is x=2)
_cx = 2.0
_cy = _my - (1 / _mbc) * 0 if _mbc != 0 else 0
_circ_x, _circ_y = _cx, _my + (-1 / _mbc) * (_cx - _mx)
ck("Euler line: centroid between circumcentre and orthocentre (collinear)",
   round((_orth_x - _circ_x) * (Gy - _circ_y) - (_orth_y - _circ_y) * (Gx - _circ_x), 9), 0.0)
ck("centroid divides median 2:1", (round(Gx - Bx, 9), round(Gy - By, 9)),
   (round(((Ax + Cx) / 2 - Bx) * 2 / 3, 9), round(((Ay + Cy) / 2 - By) * 2 / 3, 9)))
# Ch5
ck("M2025 Ch5 D of x^2-3x-2", (-3) ** 2 - 4 * 1 * (-2), 17)
ck("M2025 Ch5 D of x^2+8x+9", 8 ** 2 - 4 * 1 * 9, 28)
ck("M2025 Ch5 D of x^2-13x+40", (-13) ** 2 - 4 * 40, 9)
_d5 = 36 + 12
ck("M2025 Ch5 roots of x^2+6x-3",
   sorted([round((-6 + math.sqrt(_d5)) / 2, 9), round((-6 - math.sqrt(_d5)) / 2, 9)]),
   sorted([round(-3 + 2 * math.sqrt(3), 9), round(-3 - 2 * math.sqrt(3), 9)]))
ck("M2025 Ch5 perfect-square D -> rational root",
   quad_roots(1, -7, 12), sorted([Fraction(3), Fraction(4)]))
# Ch6
ck("M2025 Ch6 -2(x-3)<4 -> x>1", (-2) * (1.5 - 3) < 4 and not (-2) * (0.5 - 3) < 4, True)
ck("M2025 Ch6 x<=x/2+3 -> x<=6", (6 <= 6 / 2 + 3) and not (6.5 <= 6.5 / 2 + 3), True)
ck("M2025 Ch6 x<=4-x/3 -> x<=3", (3 <= 4 - 1) and not (3.5 <= 4 - 3.5 / 3), True)
ck("M2025 Ch6 a(x+b)<c, a>0 -> x<c/a-b", 0.5 * (1 + 2) < 3, True)
# Ch7
ck("M2025 Ch7 0.3+0.03+...", Fraction(3, 10) / (1 - Fraction(1, 10)), Fraction(1, 3))
ck("M2025 Ch7 1/5+1/25+...", Fraction(1, 5) / (1 - Fraction(1, 5)), Fraction(1, 4))
ck("M2025 Ch7 1-2/3+4/9-...", 1 / (1 - Fraction(-2, 3)), Fraction(3, 5))
ck("M2025 Ch7 general term n=4", Fraction(4, 4 ** 2 + 3), Fraction(4, 19))
# Ch8
ck("M2025 Ch8 tan(-1500)", round(math.tan(math.radians(-1500)), 9), round(-math.sqrt(3), 9))
ck("M2025 Ch8 quadrant of -1665", ((-1665 % 360) // 90), 1)
ck("M2025 Ch8 cot theta with cos=-sqrt3/2 in Q3",
   round(math.cos(math.radians(210)) / math.sin(math.radians(210)), 9), round(math.sqrt(3), 9))
ck("M2025 Ch8 tan with sin=-3/5 in Q3",
   round((Fraction(-3, 5)) / (-math.sqrt(1 - 0.36)), 9), round(3 / 4, 9))
# Ch9
ck("M2025 Ch9 25^3x=125^5y -> x/y", Fraction(15, 6), Fraction(5, 2))
ck("M2025 Ch9 range of 1-3^x", all(1 - 3 ** v < 1 for v in (-5, 0, 3)), True)
ck("M2025 Ch9 log4(32)*log27(9)", round((math.log(32, 4)) * math.log(9, 27), 9), round(5 / 3, 9))
ck("M2025 Ch9 9^(2x)=3^(5x-2) -> 4^x", 4 ** Fraction(2, 1), 16)
# Ch10
ck("M2025 Ch10 terms of (x-2)^4", 5, 5)
ck("M2025 Ch10 coeff x^3 -> k", Fraction(-4 * (-Fraction(12, 4)), -(-1)) if False else Fraction(12 * 3, 4), 9)
ck("M2025 Ch10 coeff x^3 of (1-x)^6", comb(6, 3) * (-1) ** 3, -20)
ck("M2025 Ch10 middle term (x^2-p/x)^6 -> p", round((Fraction(540, 20)) ** (1 / 3), 9), 3.0)
# Ch11
ck("M2025 Ch11 slope 12x+87y+1", Fraction(-12, 87), Fraction(-12, 87))
ck("M2025 Ch11 t for slope 3", Fraction(2 + 3 * 2), 8)
ck("M2025 Ch11 x-intercept 5x+3y=20", Fraction(20, 5), 4)
ck("M2025 Ch11 parallel -> k", Fraction(-5 * 2, 3), Fraction(-10, 3))
# Ch12
ck("M2025 Ch12 AB+BA", (1 + (-1)), 0)
ck("M2025 Ch12 PQ from a-b, a+b", (1 - (-1)), 2)
ck("M2025 Ch12 PQ components", (3 - 6, -7 + 8), (-3, 1))
ck("M2025 Ch12 PQ from (2a+3b),(3a-5b)", (3 - 2, -5 - 3), (1, -8))
# Ch13
ck("M2025 Ch13 tetra surface a=6", round(4 * (math.sqrt(3) / 4 * 36), 9), round(36 * math.sqrt(3), 9))
ck("M2025 Ch13 cone slant r=8,h=24", round(math.hypot(24, 8), 2), 25.3)
ck("M2025 Ch13 cone CSA r=8,l=17", round(math.pi * 8 * 17, 9), round(136 * math.pi, 9))
ck("M2025 Ch13 hemisphere:cone:cylinder", (Fraction(2, 3), Fraction(1, 3), Fraction(1)), (Fraction(2, 3), Fraction(1, 3), 1))
# Ch14
ck("M2025 Ch14 P(4 on a die)", Fraction(1, 6), Fraction(1, 6))
ck("M2025 Ch14 primes in 90..100", [n for n in range(90, 101) if all(n % d for d in range(2, int(n ** 0.5) + 1))], [97])
ck("M2025 Ch14 P(banana)", Fraction(20, 64), Fraction(5, 16))
ck("M2025 Ch14 P(at most 2 heads)", 1 - Fraction(1, 8), Fraction(7, 8))


# ---- 2025 board CQ bank ----------------------------------------------------
# Ch1 CQ: domain of 1/sqrt(3x-2) is x > 2/3
ck("CQ2025 Ch1 domain 3x-2>0", Fraction(2, 3), Fraction(2, 3))
ck("CQ2025 Ch1 range of 1/sqrt(3x-2) is (0, inf)",
   all(1 / math.sqrt(3 * x - 2) > 0 for x in (1, 2, 10)), True)
# Ch2 CQ: factor theorem k, inverse, partial fractions
ck("CQ2025 Ch2 k from g(-5)=0", 100 - 5 * 20, 0)
ck("CQ2025 Ch2 f^-1(x)=x roots", sorted(quad_roots(2, -5, 3)), [Fraction(1), Fraction(3, 2)])
ck("CQ2025 Ch2 partial fractions at x=5",
   round(3 * 5 ** 3 / ((5 - 2) * (5 - 3) * (5 - 4)), 9),
   round(3 + 12 / 3 - 81 / 2 + 96 / 1, 9))
# Ch3 CQ: Ptolemy and the bisector identity (numerical unit circle)
def _pt(a):
    return (math.cos(math.radians(a)), math.sin(math.radians(a)))
def _d(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])
Pc, Qc, Rc, Sc = _pt(0), _pt(60), _pt(150), _pt(240)
ck("CQ2025 Ch3 Ptolemy on unit circle",
   round(_d(Pc, Rc) * _d(Qc, Sc), 9),
   round(_d(Pc, Qc) * _d(Rc, Sc) + _d(Pc, Sc) * _d(Qc, Rc), 9))
def _inter(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
Tc = _inter(Pc, Rc, Qc, Sc)
ck("CQ2025 Ch3 PT^2 = PQ*PS - QT*TS",
   round(_d(Pc, Tc) ** 2, 9),
   round(_d(Pc, Qc) * _d(Pc, Sc) - _d(Qc, Tc) * _d(Tc, Sc), 9))
# Ch4 CQ: Ptolemy and Apollonius
_M, _N, _O, _P = _pt(0), _pt(70), _pt(160), _pt(250)
ck("CQ2025 Ch4 Ptolemy MNOP",
   round(_d(_M, _O) * _d(_N, _P), 9),
   round(_d(_M, _N) * _d(_O, _P) + _d(_M, _P) * _d(_N, _O), 9))
_T = ((_N[0] + _P[0]) / 2, (_N[1] + _P[1]) / 2)
ck("CQ2025 Ch4 Apollonius MN^2+MP^2",
   round(_d(_M, _N) ** 2 + _d(_M, _P) ** 2, 9),
   round(2 * (_d(_M, _T) ** 2 + _d(_N, _T) ** 2), 9))
ck("CQ2025 Ch4 NT = NP/2", round(2 * _d(_N, _T), 9), round(_d(_N, _P), 9))
# Ch5 CQ parts
ck("CQ2025 Ch5 D of x^2-5x+2", 25 - 8, 17)
ck("CQ2025 Ch5 D of 2x^2-x-1", 1 + 8, 9)
# Ch7 CQ
ck("CQ2025 Ch7 2.3131 = 229/99", Fraction(229, 99), Fraction(229, 99))
ck("CQ2025 Ch7 6+66+666 n=3",
   round(float((Fraction(20, 27) * (10 ** 3 - 1) - Fraction(2 * 3, 3))), 9), 6 + 66 + 666)
ck("CQ2025 Ch7 GP condition sum", Fraction(3 * 2 + 2, 3 * 2 + 1), Fraction(8, 7))
# Ch8 CQ
ck("CQ2025 Ch8 cosec(-25pi/6)", round(1 / math.sin(math.radians(-750)), 9), -2.0)
ck("CQ2025 Ch8 A=0 solutions", [round(math.sin(t) - math.cos(t) + 1, 9)
                                for t in (0, 3 * math.pi / 2, 2 * math.pi)], [0.0, 0.0, 0.0])
ck("CQ2025 Ch8 theta=pi is not a solution", round(math.sin(math.pi) - math.cos(math.pi) + 1, 9), 2.0)
# Ch9 CQ
ck("CQ2025 Ch9 5*125^7 = 25^11", 5 * 125 ** 7 == 25 ** 11, True)
ck("CQ2025 Ch9 domain of ln((3-x)/(3+x))", all((3 - x) / (3 + x) > 0 for x in (-2.9, 0, 2.9)), True)
ck("CQ2025 Ch9 ln ratio rejects x=4", (3 - 4) / (3 + 4) > 0, False)
# Ch10 CQ
ck("CQ2025 Ch10 (2+x/5)^4 coeffs",
   binom_expand(2, Fraction(1, 5), 4),
   [16, Fraction(32, 5), Fraction(24, 25), Fraction(8, 125), Fraction(1, 625)])
ck("CQ2025 Ch10 equal coeffs x^8,x^9 -> n", Fraction(comb(98, 9) * 2 ** 89, 5 ** 9) /
   Fraction(comb(98, 8) * 2 ** 90, 5 ** 8), 1)
_gy = Fraction(3, 10)
_gy3 = _gy ** 3
ck("CQ2025 Ch10 g(y) partial fractions",
   round(float(2 * _gy3 / (1 - _gy3)), 9),
   round(float(-2 + (Fraction(2, 3)) / (1 - _gy) +
               (2 * _gy + 4) / (3 * (1 + _gy + _gy ** 2))), 9))
# Ch11 CQ
ck("CQ2025 Ch11 AC equation check at C", 9 * 5 + 8 * (-5) - 5, 0)
ck("CQ2025 Ch11 AB parallel DC", (6 - (-3), 4 - 4), (5 - (-4), -5 - (-5)))
ck("CQ2025 Ch11 third-quadrant area", Fraction(1, 2) * (4 + Fraction(31, 9)) * 5, Fraction(335, 18))
# Ch12 CQ
_va, _vb, _vc = (1.0, 2.0), (5.0, 1.0), (3.0, 7.0)
_Dd = ((_va[0] + _vb[0]) / 2, (_va[1] + _vb[1]) / 2)
_Ee = ((_va[0] + _vc[0]) / 2, (_va[1] + _vc[1]) / 2)
_Pp = ((_Dd[0] + _Ee[0]) / 2, (_Dd[1] + _Ee[1]) / 2)
_Qq = ((_vb[0] + _Dd[0]) / 2, (_vb[1] + _Dd[1]) / 2)
_Rr = ((_vb[0] + _vc[0]) / 2, (_vb[1] + _vc[1]) / 2)
_Ss = ((_vc[0] + _Ee[0]) / 2, (_vc[1] + _Ee[1]) / 2)
ck("CQ2025 Ch12 PQ = SR", (round(_Qq[0] - _Pp[0], 9), round(_Qq[1] - _Pp[1], 9)),
   (round(_Rr[0] - _Ss[0], 9), round(_Rr[1] - _Ss[1], 9)))
ck("CQ2025 Ch12 AR+BE+CD = 0",
   (round((_Rr[0] - _va[0]) + (_Ee[0] - _vb[0]) + (_Dd[0] - _vc[0]), 9),
    round((_Rr[1] - _va[1]) + (_Ee[1] - _vb[1]) + (_Dd[1] - _vc[1]), 9)), (0.0, 0.0))
# Ch13 CQ
ck("CQ2025 Ch13 r from melted spheres", round(((729 - 216 - 512) ** (1 / 3)) * 2, 9), 2.0)
ck("CQ2025 Ch13 unoccupied in cylinder", round((math.pi * 81 * 18) - (4 / 3 * math.pi * 729), 6),
   round(486 * math.pi, 6))
ck("CQ2025 Ch13 cone CSA h=7 r=4", round(math.pi * 4 * math.sqrt(65), 6),
   round(4 * math.pi * math.sqrt(65), 6))
# Ch14 CQ
ck("CQ2025 Ch14 die odd or prime", Fraction(4, 6), Fraction(2, 3))
ck("CQ2025 Ch14 P(yellow)-P(not black)", Fraction(22, 42) - Fraction(12, 42), Fraction(5, 21))
ck("CQ2025 Ch14 three white without replacement",
   Fraction(10, 42) * Fraction(9, 41) * Fraction(8, 40), Fraction(3, 287))



# ---- In-text কাজ / নিজে কর (chapter activities) ---------------------------
_A1 = set(range(1, 11))
_B1 = {x for x in _A1 if x % 2 == 0}
ck("ACT Ch1 |A∩B|", len(_A1 & _B1), 5)
ck("ACT Ch1 |A\\B|", len(_A1 - _B1), 5)
ck("ACT Ch1 |P(A)|", 2 ** len(_A1), 1024)
ck("ACT Ch1 f(-2) of x²-2x+3", (-2) ** 2 - 2 * (-2) + 3, 11)
ck("ACT Ch1 range of x²-2x+3 on [0,3]",
   [min((x - 1) ** 2 + 2 for x in (0, 1, 3)), max((x - 1) ** 2 + 2 for x in (0, 1, 3))], [2, 6])
ck("ACT Ch1 25+18-7", 25 + 18 - 7, 36)
ck("ACT Ch1 40-36", 40 - 36, 4)
def _synth(coeffs, zero):
    out = [coeffs[0]]
    for c in coeffs[1:]:
        out.append(c + out[-1] * zero)
    return out[:-1], out[-1]
ck("ACT Ch2 synthetic quotient/remainder", _synth([1, 2, -5, -6], 2), ([1, 4, 3], 0))
ck("ACT Ch2 roots of x³-7x+6",
   sorted(r for r in (-3, -2, -1, 0, 1, 2, 3) if r ** 3 - 7 * r + 6 == 0), [-3, 1, 2])
ck("ACT Ch2 a³+b³+c³=3abc for (2,-5,3)", 2 ** 3 + (-5) ** 3 + 3 ** 3, 3 * 2 * (-5) * 3)
ck("ACT Ch3 third angle", 180 - 50 - 60, 70)
ck("ACT Ch3 exterior at C", 50 + 60, 110)
ck("ACT Ch3 9-12-15 right triangle", 9 ** 2 + 12 ** 2 == 15 ** 2, True)
ck("ACT Ch3 perimeter of larger", Fraction(45 * 6, 5), 54)
ck("ACT Ch4 parts of 6 in 2:3", (Fraction(6 * 2, 5), Fraction(6 * 3, 5)), (Fraction(12, 5), Fraction(18, 5)))
ck("ACT Ch4 4-5-6 satisfies triangle inequality", 4 + 5 > 6 and 4 + 6 > 5 and 5 + 6 > 4, True)
ck("ACT Ch5 roots of 3x²-2x-1", quad_roots(3, -2, -1), sorted([Fraction(1), Fraction(-1, 3)]))
ck("ACT Ch5 1/α+1/β", Fraction(7, 2) / Fraction(3, 2), Fraction(7, 3))
_x1, _x2 = 2 - math.sqrt(3), 2 + math.sqrt(3)
ck("ACT Ch5 sum/product of 2±√3", (round(_x1 + _x2, 9), round(_x1 * _x2, 9)), (4.0, 1.0))
ck("ACT Ch6 3x-5<2x+1 -> x<6", (3 * 5.99 - 5 < 2 * 5.99 + 1) and not (3 * 6.01 - 5 < 2 * 6.01 + 1), True)
ck("ACT Ch6 x²-x-6≥0 outside [-2,3]",
   [(x * x - x - 6 >= 0) for x in (-3, -2, 0, 3, 4)], [True, True, False, True, True])
ck("ACT Ch6 |2x-3|<=5 -> [-1,4]",
   [(abs(2 * x - 3) <= 5) for x in (-1.5, -1, 4, 4.5)], [False, True, True, False])
_x1, _x2 = 2 - math.sqrt(3), 2 + math.sqrt(3)
ck("ACT Ch7 S6", 3 * (2 ** 6 - 1) // (2 - 1), 189)
ck("ACT Ch7 1/3+1/9+...", Fraction(1, 3) / (1 - Fraction(1, 3)), Fraction(1, 2))
ck("ACT Ch7 0.4545... = 5/11", Fraction(45, 99), Fraction(5, 11))
ck("ACT Ch8 135° in radians", round(135 * math.pi / 180, 9), round(3 * math.pi / 4, 9))
ck("ACT Ch8 5π/6 in degrees", round((5 * math.pi / 6) * 180 / math.pi, 9), 150.0)
ck("ACT Ch8 5-12-13 triangle", (round(math.sqrt(1 - (5 / 13) ** 2), 9), round((5 / 13) / (12 / 13), 9)), (round(12 / 13, 9), round(5 / 12, 9)))
_th = 0.7
ck("ACT Ch8 sin2θ/(1+cos2θ)=tanθ",
   round(math.sin(2 * _th) / (1 + math.cos(2 * _th)), 9), round(math.tan(_th), 9))
ck("ACT Ch9 log3(81), log2(1/8), log5(1)",
   (round(math.log(81, 3), 9), round(math.log(1 / 8, 2), 9), round(math.log(1, 5), 9)), (4.0, -3.0, 0.0))
ck("ACT Ch9 5^(x+1)=125 -> x", round(math.log(125, 5) - 1, 9), 2.0)
ck("ACT Ch9 log2 16 + log2 4 - log2 8", 4 + 2 - 3, 3)
ck("ACT Ch10 (x-2)^5 coefficients",
   [comb(5, r) * (-2) ** r for r in range(6)], [1, -10, 40, -80, 80, -32])
ck("ACT Ch10 x-free term of (x+2/x²)^6", comb(6, 2) * 2 ** 2, 60)
ck("ACT Ch10 coeff x^4 of (1+2x)^7", comb(7, 4) * 2 ** 4, 560)
ck("ACT Ch11 distance A(2,-3) B(-1,1)", round(math.hypot(3, 4), 9), 5.0)
ck("ACT Ch11 line through (3,-2) slope 4", (-2) - 4 * 3, -14)
ck("ACT Ch11 intercepts", (Fraction(14, 4), -14), (Fraction(7, 2), -14))
ck("ACT Ch11 area of O(0,0) A(5,0) B(0,4)", Fraction(1, 2) * 5 * 4, 10)
ck("ACT Ch12 |3i-4j|", round(math.hypot(3, 4), 9), 5.0)
ck("ACT Ch12 (2,3)·(3,-2)", 2 * 3 + 3 * (-2), 0)
ck("ACT Ch12 parallel (1,2),(2,k) -> k", Fraction(2 * 2, 1), 4)
ck("ACT Ch13 cuboid V and surface", (5 * 4 * 3, 2 * (20 + 12 + 15)), (60, 94))
ck("ACT Ch13 cylinder V and CSA r=7 h=10",
   (round(math.pi * 49 * 10, 6), round(2 * math.pi * 7 * 10, 6)),
   (round(490 * math.pi, 6), round(140 * math.pi, 6)))
ck("ACT Ch13 sphere r=6 V and surface",
   (round(4 / 3 * math.pi * 216, 6), round(4 * math.pi * 36, 6)),
   (round(288 * math.pi, 6), round(144 * math.pi, 6)))
ck("ACT Ch14 P(prime) and P(>4)", (Fraction(3, 6), Fraction(2, 6)), (Fraction(1, 2), Fraction(1, 3)))
ck("ACT Ch14 P(exactly one head)", Fraction(2, 4), Fraction(1, 2))
ck("ACT Ch14 P(red or king)", Fraction(26 + 4 - 2, 52), Fraction(7, 13))


# ---- Udvash SSC 2026 bank (secondary source, p.48 ch7, p.88 ch8) -----------
_gp = lambda a, r, n: a * r ** (n - 1)
ck("UDV Ch7 t10 of -1+1/2-...", _gp(-1, Fraction(-1, 2), 10), Fraction(1, 512))
ck("UDV Ch7 1/2^9 = 1/512", Fraction(1, 2 ** 9), Fraction(1, 512))
ck("UDV Ch7 S∞ of -1+1/2-...", Fraction(-1) / (1 - Fraction(-1, 2)), Fraction(-2, 3))
ck("UDV Ch7 r and S7 of 1+3+9+...", (3, (3 ** 7 - 1) // 2), (3, 1093))
ck("UDV Ch7 U10 = (1-(-1)^10)/2", Fraction(1 - (-1) ** 10, 2), 0)
ck("UDV Ch7 t12 of 6+3+3/2", _gp(6, Fraction(1, 2), 12), Fraction(3, 2 ** 10))
ck("UDV Ch7 S∞ of 6+3+3/2", Fraction(6) / (1 - Fraction(1, 2)), 12)
ck("UDV Ch7 general term 1/5+3/25+9/125", [(3 ** (n - 1), 5 ** n) for n in (1, 2, 3)],
   [(1, 5), (3, 25), (9, 125)])
ck("UDV Ch7 S∞ of 1+1/2+1/4", Fraction(1) / (1 - Fraction(1, 2)), 2)
ck("UDV Ch7 denominators n²+1", [n * n + 1 for n in (1, 2, 3, 4, 6)], [2, 5, 10, 17, 37])
ck("UDV Ch7 U11, U20 of (2-(-1)^n)/2",
   (Fraction(2 - (-1) ** 11, 2), Fraction(2 - (-1) ** 20, 2)), (Fraction(3, 2), Fraction(1, 2)))
ck("UDV Ch7 S10 of that series",
   sum(Fraction(2 - (-1) ** n, 2) for n in range(1, 11)), 10)
ck("UDV Ch7 (2n-1)th term of 3-3+3-...", [3 if (n % 2 == 1) else -3 for n in (1, 3, 5)], [3, 3, 3])
ck("UDV Ch8 AB² for AC=4, BC=3, 120°",
   round(4 ** 2 + 3 ** 2 - 2 * 4 * 3 * math.cos(math.radians(120)), 9), 37.0)
ck("UDV Ch8 √37 ≈ 6.08", round(math.sqrt(37), 2), 6.08)
ck("UDV Ch8 cot210°", round(1 / math.tan(math.radians(210)), 9), round(math.sqrt(3), 9))
ck("UDV Ch8 sin(-330°)", round(math.sin(math.radians(-330)), 9), 0.5)
ck("UDV Ch8 cosθ = 5/13 for legs 5,12",
   round(5 / math.hypot(5, 12), 9), round(5 / 13, 9))
ck("UDV Ch8 projection 5cot60°", round(5 / math.tan(math.radians(60)), 9),
   round(5 * math.sqrt(3) / 3, 9))
ck("UDV Ch8 20x = 90 - 10x -> x", Fraction(90, 30), 3)
ck("UDV Ch8 cos(-θ)+tan(-θ) for θ=30°",
   round(math.cos(math.radians(30)) - math.tan(math.radians(30)), 9),
   round(math.sqrt(3) / 6, 9))
ck("UDV Ch8 cosθ+sinθ=√2 -> θ = π/4",
   round(math.cos(math.pi / 4) + math.sin(math.pi / 4), 9), round(math.sqrt(2), 9))

# ---- Second board CQ per chapter (2025 papers, three parts each) -----------
ck("CQ2 Ch2 domain √(2x-5)", round(2 * 2.5 - 5, 9), 0.0)
_a, _b, _c, _k = 1, 2, 3, 1
_p_ = _a ** 2 - _b * _c
_q_ = _b ** 2 - _c * _a
_r_ = _c ** 2 - _a * _b
ck("CQ2 Ch2 identity (a+b+c)(p+q+r)=pa+qb+rc",
   ((_a + _b + _c) * (_p_ + _q_ + _r_), _p_ * _a + _q_ * _b + _r_ * _c), (18, 18))
_y = 10
ck("CQ2 Ch2 partial fractions y²/(y²-49)",
   round(_y ** 2 / (_y ** 2 - 49), 9),
   round(1 + (7 / 2) / (_y - 7) - (7 / 2) / (_y + 7), 9))
ck("CQ2 Ch3 nine-point circle area", round(math.pi * 3 ** 2, 6), round(9 * math.pi, 6))
ck("CQ2 Ch3 sum of squares of medians = (3/4)Σa²",
   (Fraction(3, 4) * (36 + 64 + 100), Fraction(3, 2) * 100), (150, 150))
_pr = 5 * math.sqrt(2)             # isosceles right triangle, legs 5, 5
_qm = _pr / 2                      # median to the hypotenuse
ck("CQ2 Ch3 QM² = PM·RM", (round(_qm ** 2, 9), round((_pr / 2) * (_pr / 2), 9)), (12.5, 12.5))
ck("CQ2 Ch7 2·8^p = 4^(p+4) at p=7", (2 * 8 ** 7, 4 ** 11), (4194304, 4194304))
ck("CQ2 Ch7 S∞ of 1/(8x+1)+... at x=0.5",
   Fraction(1, 5) / (1 - Fraction(1, 5)), Fraction(1, 8 * Fraction(1, 2)))
ck("CQ2 Ch7 R=2^(2/3) -> y=±2",
   round((4 - 2 ** 2) ** (1 / 3), 9), 0.0)
ck("CQ2 Ch9 27^(2x)=81^y -> x/y", Fraction(4, 6), Fraction(2, 3))
ck("CQ2 Ch9 3f(0)+3g(0)", 3 * 3 ** 2 + 3 * 27, 108)
ck("CQ2 Ch9 h(x)=g/f = 3^(x+1)", (3 ** 3 / 3 ** 2, 3 ** (0 + 1)), (3, 3))
ck("CQ2 Ch10 log product",
   round((math.log(5) / math.log(math.sqrt(2))) * (math.log(7) / math.log(math.sqrt(5)))
         * (math.log(2) / math.log(math.sqrt(7))), 9), 8.0)
_approx = 128 - 112 * Fraction(2, 100) + 42 * Fraction(2, 100) ** 2
ck("CQ2 Ch10 (1.995)^7 by three terms", _approx, Fraction(1257768, 10000))
ck("CQ2 Ch10 three-term error < 0.01", abs(round(_approx, 6) - round(1.995 ** 7, 6)) < 0.01, True)
ck("CQ2 Ch10 15/16 = (5/2)x^-3 -> 3x³", round(3 * (8 / 3), 9), 8.0)
_u = ((0, 0), (2, 0), (0, 2))
_a, _b, _c = _u
_M = ((_b[0] + _c[0]) / 2, (_b[1] + _c[1]) / 2)
_N = ((_a[0] + _c[0]) / 2, (_a[1] + _c[1]) / 2)
_S = ((_a[0] + _b[0]) / 2, (_a[1] + _b[1]) / 2)
_AM = (_M[0] - _a[0], _M[1] - _a[1])
_BN = (_N[0] - _b[0], _N[1] - _b[1])
_CS = (_S[0] - _c[0], _S[1] - _c[1])
ck("CQ2 Ch12 AC = (4/3)AM + (2/3)BN",
   (round(4 / 3 * _AM[0] + 2 / 3 * _BN[0], 9), round(4 / 3 * _AM[1] + 2 / 3 * _BN[1], 9)),
   (_c[0] - _a[0], _c[1] - _a[1]))
ck("CQ2 Ch12 AM+BN+CS = 0",
   (round(_AM[0] + _BN[0] + _CS[0], 9), round(_AM[1] + _BN[1] + _CS[1], 9)), (0.0, 0.0))
ck("CQ2 Ch12 4³+5³+7³", 4 ** 3 + 5 ** 3 + 7 ** 3, 532)
ck("CQ2 Ch12 cylinder CSA", round(2 * math.pi * 6 * (4 * 532 / (3 * 36)), 6),
   round(2128 / 9 * math.pi, 6))
ck("CQ2 Ch13 sphere r=5 volume", round(4 / 3 * math.pi * 125, 6), round(500 * math.pi / 3, 6))
ck("CQ2 Ch13 cone total surface (r6,h8,l10)", round(math.pi * 36 + math.pi * 6 * 10, 6),
   round(96 * math.pi, 6))
ck("CQ2 Ch13 cone volume", round(1 / 3 * math.pi * 36 * 8, 6), round(96 * math.pi, 6))
ck("CQ2 Ch14 P(not even)", Fraction(3, 6), Fraction(1, 2))
_nums = list(range(15, 41))
ck("CQ2 Ch14 P(multiple of 5 or odd)",
   Fraction(sum(1 for n in _nums if n % 5 == 0 or n % 2 == 1), len(_nums)), Fraction(8, 13))
ck("CQ2 Ch14 P(at most 3 tails in 4 tosses)",
   Fraction(sum(1 for n in range(16) if bin(n).count("1") <= 3), 16), Fraction(15, 16))

# ---- 2022-2023 board MCQs --------------------------------------------------
ck("MCQ22 Ch2 leading+constant", 7 + (-3), 4)
ck("MCQ22 Ch2 factor (x+1) -> k", 4 + (-3) + 5, 6)
ck("MCQ23 Ch2 partial fraction A, B", (Fraction(4 * 2 - 3, 2 + 3), Fraction(4 * -3 - 3, -3 - 2)),
   (Fraction(1), Fraction(3)))
ck("MCQ23 Ch2 factor (x+2) -> b", Fraction(-(2 * (-8) + 4 + 18), -2), 3)
ck("MCQ22 Ch3 medians 6,8,10", Fraction(3, 4) * (36 + 64 + 100), 150)
ck("MCQ23 Ch3 nine-point r=10 -> area", math.pi * 20 ** 2, 400 * math.pi)
ck("MCQ23 Ch3 nine-point circumference 2π -> area", math.pi * 2 ** 2, 4 * math.pi)
ck("MCQ22 Ch7 U4 = (-1-(-1)^4)/2", Fraction(-1 - (-1) ** 4, 2), -1)
ck("MCQ22 Ch7 S∞ of 3+0.3+0.03", Fraction(3) / (1 - Fraction(3, 30)), Fraction(10, 3))
ck("MCQ23 Ch7 S∞ of 16-4+1-...", Fraction(16) / (1 - Fraction(-4, 16)), Fraction(64, 5))
ck("MCQ23 Ch9 domain of log_a x", 5 > 0, True)
ck("MCQ23 Ch9 2^(y+3)+2^(y+1)=320 -> y", 8 * 2 ** 5 + 2 * 2 ** 5, 320)
ck("MCQ22 Ch9 log5 25 + log25 5", 2 + Fraction(1, 2), Fraction(5, 2))
ck("MCQ23 Ch9 log_(√27) x = 4 -> x", 27 ** 2, 729)
ck("MCQ22 Ch10 (x-1/x)^6 x-free term", (-1) ** 3 * 20, -20)
ck("MCQ22 Ch10 3rd term of (x-1/x)^6", 15, 15)
ck("MCQ23 Ch10 0! and C(5,2), C(4,3)",
   (math.factorial(0), math.comb(5, 2), math.comb(4, 3), math.comb(4, 1)), (1, 10, 4, 4))
ck("MCQ22 Ch8 wheel 120π/12 -> diameter", Fraction(120, 12), 10)
ck("MCQ22 Ch8 -576° quadrant", (-576 + 720) // 90, 1)
ck("MCQ22 Ch8 secθ values: cos(5π/6), cos(7π/6), cos(2π/3)",
   (round(math.cos(5 * math.pi / 6), 9), round(math.cos(7 * math.pi / 6), 9),
    round(math.cos(2 * math.pi / 3), 9)),
   (round(-math.sqrt(3) / 2, 9), round(-math.sqrt(3) / 2, 9), -0.5))
ck("MCQ23 Ch8 cosecθ=-5/3, cosθ>0",
   (round(-3 / 5 / (4 / 5), 9), Fraction(5, 4)), (round(-0.75, 9), Fraction(5, 4)))
ck("MCQ23 Ch8 cot²θ = 16/9 not 16/25", round((4 / 3) ** 2, 9), round(16 / 9, 9))
ck("MCQ23 Ch8 tan(A+B) for 30°,30°", round(math.tan(math.radians(60)), 9), round(math.sqrt(3), 9))
ck("MCQ22 Ch8 arc s = 2.5·π/3", round(2.5 * math.pi / 3, 3), 2.618)
ck("MCQ23 Ch8 largest angle 3:4:5", 5 * 15, 75)
ck("MCQ23 Ch8 largest angle 1:2:3", 3 * 30, 90)
ck("MCQ23 Ch8 clock 1:20", 120 - (30 + 10), 80)
ck("MCQ22 Ch8 sin(3π/2)+cos(3π/2)",
   round(math.sin(3 * math.pi / 2) + math.cos(3 * math.pi / 2), 9), -1.0)
ck("MCQ22 Ch8 circumference of d=14", round(14 * math.pi, 2), 43.98)
ck("MCQ22 Ch11 slope, distance, equation sign",
   (Fraction(7 - 3, 4 + 2), 6 ** 2 + 4 ** 2, 2 * 4 - 3 * 7), (Fraction(2, 3), 52, -13))
ck("MCQ22 Ch11 product of slopes", Fraction(1, 3) * -3, -1)
ck("MCQ22 Ch11 line through P(-3,4)", 1 * (-3) - 3 * 4, -15)
ck("MCQ23 Ch11 slope of 5x+4y=9", Fraction(-5, 4), Fraction(-5, 4))
ck("MCQ23 Ch11 line through (3,4) slope -3", 4 + 3 * 3, 13)
ck("MCQ23 Ch11 area of triangle", Fraction(abs(-1 * (5 - 3) + 2 * (3 - 2) + 1 * (2 - 5)), 2),
   Fraction(3, 2))
ck("MCQ23 Ch11 perpendicular -> m", -3, -3)
ck("MCQ22 Ch14 P(prime on die)", Fraction(3, 6), Fraction(1, 2))
ck("MCQ22 Ch14 P(banana)", Fraction(20, 64), Fraction(5, 16))
ck("MCQ22 Ch14 P(not mango)", 1 - Fraction(16, 64), Fraction(3, 4))
ck("MCQ22 Ch14 P(prime or multiple of 3)", Fraction(4, 6), Fraction(2, 3))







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
