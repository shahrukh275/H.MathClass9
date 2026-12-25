# Mathematical QA Report

Independent recomputation with pure-Python exact arithmetic (`python_scripts/qa_math.py`).

**Result: 78/78 checks passed, 0 failed.**

| Check | Result |
|---|---|
| Ch1 |A∪B| | PASS |
| Ch1 |A∩B| | PASS |
| Ch1 |A\B| | PASS |
| Ch1 inclusion-exclusion | PASS |
| Ch1 subsets of 3-set | PASS |
| Ch2 factor x³-6x²+11x-6 | PASS |
| Ch2 factor x³+6x²+11x+6 | PASS |
| Ch2 factor x³-2x²-5x+6 | PASS |
| Ch2 remainder p(2) x³-4x²+5x-2 | PASS |
| Ch2 k divisibility | PASS |
| Ch3 3-4-5 | PASS |
| Ch3 5-12-13 | PASS |
| Ch3 similar areas 2:3 | PASS |
| Ch3 larger area 45 | PASS |
| Ch5 roots 2x²-5x+3 | PASS |
| Ch5 roots 2x²-7x+3 | PASS |
| Ch5 k equal roots x²+kx+9 | PASS |
| Ch5 α²+β² x²-5x+6 | PASS |
| Ch5 roots x²-3x-10 | PASS |
| Ch5 α²+β² 2x²-7x+3 | PASS |
| Ch6 x²-5x+6<0 sign pattern | PASS |
| Ch6 |x-2|<4 endpoints | PASS |
| Ch7 1+1/2+... = 2 | PASS |
| Ch7 8+4+... = 16 | PASS |
| Ch7 0.1212... = 4/33 | PASS |
| Ch7 0.2727... = 3/11 | PASS |
| Ch7 9+3+... = 13.5 | PASS |
| Ch8 sin75 exact | PASS |
| Ch8 sin15 exact | PASS |
| Ch8 arc r=7 θ=π/3 | PASS |
| Ch8 150° in rad | PASS |
| Ch9 log2 32 | PASS |
| Ch9 3^(2x-1)=27 -> x | PASS |
| Ch9 log2 equation -> x=4 | PASS |
| Ch10 (2x+3)^4 | PASS |
| Ch10 5th term (x+2)^6 coeff x² | PASS |
| Ch10 coeff x³ in (2+3x)^5 | PASS |
| Ch10 middle term (x+1/x)^6 | PASS |
| Ch10 C(6,2) | PASS |
| Ch11 distance (1,2)-(4,6) | PASS |
| Ch11 midpoint | PASS |
| Ch11 area (0,0),(4,0),(0,3) | PASS |
| Ch11 slope (0,0)-(2,4) | PASS |
| Ch11 AB in CQ = 4√2 | PASS |
| Ch11 CQ area | PASS |
| Ch12 |3i+4j| | PASS |
| Ch12 dot (2,3)·(4,-1) | PASS |
| Ch12 k perpendicular | PASS |
| Ch13 cube V a=4 | PASS |
| Ch13 cube SA a=4 | PASS |
| Ch13 cone l r=3,h=4 | PASS |
| Ch13 cone V r=3,h=4 | PASS |
| Ch13 sphere SA r=7 | PASS |
| Ch13 sphere V r=7 | PASS |
| Ch13 cylinder V r=5,h=10 | PASS |
| Ch13 cylinder TS r=7,h=10 | PASS |
| Ch13 Euler cube | PASS |
| Ch14 P(even die) | PASS |
| Ch14 P(sum 8) | PASS |
| Ch14 P(two heads) | PASS |
| Ch14 P(king) | PASS |
| Ch14 P(not blue) | PASS |
| Ch14 P(RR with replacement) | PASS |
| B1 clock 12:30 included angle | PASS |
| B2 25^3x=125^5y -> x/y | PASS |
| B3 range of 1-3^x stays below 1 | PASS |
| B4 terms of (x-2)^4 | PASS |
| B5 coeff x^3 of (x-k/3)^4 -> k | PASS |
| B6 |AB| A(5,-3) B(-3,2) | PASS |
| B6 slope AB | PASS |
| B8 y-intercept 3x=5y+15 | PASS |
| B10 sphere surface r=11 | PASS |
| B11 unoccupied volume | PASS |
| B13 union 60+35-15 | PASS |
| B15 domain 2x-3>=0 | PASS |
| B16 degrees of x^2y,y^2z,z^2x | PASS |
| B19 discriminant x^2-3x-2 | PASS |
| B20 7^(2x-3)=6^(2x-3) -> x | PASS |

## Verification finding

The clock-angle board item (Dhaka Board 2025, p.22) is published with 195° marked.
At 12:30 the hour hand is at 15° and the minute hand at 180°, so the included angle
is 165°; 195° is the reflex angle. The deck uses the verified 165° and the solution
explains the distinction.
