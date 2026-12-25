# Mathematical QA Report

Independent recomputation with pure-Python exact arithmetic (`python_scripts/qa_math.py`).

**Result: 307/307 checks passed, 0 failed.**

## Verification findings

- The clock-angle board item (Dhaka Board 2025, p.22) is published with 195° marked.
  At 12:30 the hour hand is at 15° and the minute hand at 180°, so the included
  angle is 165°; 195° is the reflex angle. The deck uses the verified 165°.
- The Cumilla Board 2025 infinite-series item is published with 7/3 marked;
  with a = 1 and r = −2/3 the sum is 3/5. The deck uses 3/5 and says so in the
  solution steps.
- Geometry identities (Ptolemy, the angle-bisector product, Apollonius) are
  re-checked numerically on the unit circle, not copied from published answers.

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
| M2025 Ch1 domain sqrt(1-x^2) upper | PASS |
| M2025 Ch1 domain sqrt(1-x^2) rejects 1.01 | PASS |
| M2025 Ch1 range 2x+1 on [-1,2] low | PASS |
| M2025 Ch1 range 2x+1 on [-1,2] high | PASS |
| M2025 Ch1 2-5x>0 -> x<2/5 | PASS |
| M2025 Ch1 primes∩evens | PASS |
| M2025 Ch2 remainder at x=-1/2 | PASS |
| M2025 Ch2 factor (x+1) -> a | PASS |
| M2025 Ch2 (x+2) factor of cubic | PASS |
| M2025 Ch2 degree of F/G | PASS |
| M2025 Ch3 sum of medians a=4 | PASS |
| M2025 Ch3 nine-point 3 -> circumference | PASS |
| M2025 Ch3 side from median 3 | PASS |
| M2025 Ch3 acute angle B -> AC^2 < AB^2+BC^2 | PASS |
| M2025 Ch3 obtuse A -> BC^2 > AB^2+AC^2 | PASS |
| Euler line: centroid between circumcentre and orthocentre (collinear) | PASS |
| centroid divides median 2:1 | PASS |
| M2025 Ch5 D of x^2-3x-2 | PASS |
| M2025 Ch5 D of x^2+8x+9 | PASS |
| M2025 Ch5 D of x^2-13x+40 | PASS |
| M2025 Ch5 roots of x^2+6x-3 | PASS |
| M2025 Ch5 perfect-square D -> rational root | PASS |
| M2025 Ch6 -2(x-3)<4 -> x>1 | PASS |
| M2025 Ch6 x<=x/2+3 -> x<=6 | PASS |
| M2025 Ch6 x<=4-x/3 -> x<=3 | PASS |
| M2025 Ch6 a(x+b)<c, a>0 -> x<c/a-b | PASS |
| M2025 Ch7 0.3+0.03+... | PASS |
| M2025 Ch7 1/5+1/25+... | PASS |
| M2025 Ch7 1-2/3+4/9-... | PASS |
| M2025 Ch7 general term n=4 | PASS |
| M2025 Ch8 tan(-1500) | PASS |
| M2025 Ch8 quadrant of -1665 | PASS |
| M2025 Ch8 cot theta with cos=-sqrt3/2 in Q3 | PASS |
| M2025 Ch8 tan with sin=-3/5 in Q3 | PASS |
| M2025 Ch9 25^3x=125^5y -> x/y | PASS |
| M2025 Ch9 range of 1-3^x | PASS |
| M2025 Ch9 log4(32)*log27(9) | PASS |
| M2025 Ch9 9^(2x)=3^(5x-2) -> 4^x | PASS |
| M2025 Ch10 terms of (x-2)^4 | PASS |
| M2025 Ch10 coeff x^3 -> k | PASS |
| M2025 Ch10 coeff x^3 of (1-x)^6 | PASS |
| M2025 Ch10 middle term (x^2-p/x)^6 -> p | PASS |
| M2025 Ch11 slope 12x+87y+1 | PASS |
| M2025 Ch11 t for slope 3 | PASS |
| M2025 Ch11 x-intercept 5x+3y=20 | PASS |
| M2025 Ch11 parallel -> k | PASS |
| M2025 Ch12 AB+BA | PASS |
| M2025 Ch12 PQ from a-b, a+b | PASS |
| M2025 Ch12 PQ components | PASS |
| M2025 Ch12 PQ from (2a+3b),(3a-5b) | PASS |
| M2025 Ch13 tetra surface a=6 | PASS |
| M2025 Ch13 cone slant r=8,h=24 | PASS |
| M2025 Ch13 cone CSA r=8,l=17 | PASS |
| M2025 Ch13 hemisphere:cone:cylinder | PASS |
| M2025 Ch14 P(4 on a die) | PASS |
| M2025 Ch14 primes in 90..100 | PASS |
| M2025 Ch14 P(banana) | PASS |
| M2025 Ch14 P(at most 2 heads) | PASS |
| CQ2025 Ch1 domain 3x-2>0 | PASS |
| CQ2025 Ch1 range of 1/sqrt(3x-2) is (0, inf) | PASS |
| CQ2025 Ch2 k from g(-5)=0 | PASS |
| CQ2025 Ch2 f^-1(x)=x roots | PASS |
| CQ2025 Ch2 partial fractions at x=5 | PASS |
| CQ2025 Ch3 Ptolemy on unit circle | PASS |
| CQ2025 Ch3 PT^2 = PQ*PS - QT*TS | PASS |
| CQ2025 Ch4 Ptolemy MNOP | PASS |
| CQ2025 Ch4 Apollonius MN^2+MP^2 | PASS |
| CQ2025 Ch4 NT = NP/2 | PASS |
| CQ2025 Ch5 D of x^2-5x+2 | PASS |
| CQ2025 Ch5 D of 2x^2-x-1 | PASS |
| CQ2025 Ch7 2.3131 = 229/99 | PASS |
| CQ2025 Ch7 6+66+666 n=3 | PASS |
| CQ2025 Ch7 GP condition sum | PASS |
| CQ2025 Ch8 cosec(-25pi/6) | PASS |
| CQ2025 Ch8 A=0 solutions | PASS |
| CQ2025 Ch8 theta=pi is not a solution | PASS |
| CQ2025 Ch9 5*125^7 = 25^11 | PASS |
| CQ2025 Ch9 domain of ln((3-x)/(3+x)) | PASS |
| CQ2025 Ch9 ln ratio rejects x=4 | PASS |
| CQ2025 Ch10 (2+x/5)^4 coeffs | PASS |
| CQ2025 Ch10 equal coeffs x^8,x^9 -> n | PASS |
| CQ2025 Ch10 g(y) partial fractions | PASS |
| CQ2025 Ch11 AC equation check at C | PASS |
| CQ2025 Ch11 AB parallel DC | PASS |
| CQ2025 Ch11 third-quadrant area | PASS |
| CQ2025 Ch12 PQ = SR | PASS |
| CQ2025 Ch12 AR+BE+CD = 0 | PASS |
| CQ2025 Ch13 r from melted spheres | PASS |
| CQ2025 Ch13 unoccupied in cylinder | PASS |
| CQ2025 Ch13 cone CSA h=7 r=4 | PASS |
| CQ2025 Ch14 die odd or prime | PASS |
| CQ2025 Ch14 P(yellow)-P(not black) | PASS |
| CQ2025 Ch14 three white without replacement | PASS |
| ACT Ch1 |A∩B| | PASS |
| ACT Ch1 |A\B| | PASS |
| ACT Ch1 |P(A)| | PASS |
| ACT Ch1 f(-2) of x²-2x+3 | PASS |
| ACT Ch1 range of x²-2x+3 on [0,3] | PASS |
| ACT Ch1 25+18-7 | PASS |
| ACT Ch1 40-36 | PASS |
| ACT Ch2 synthetic quotient/remainder | PASS |
| ACT Ch2 roots of x³-7x+6 | PASS |
| ACT Ch2 a³+b³+c³=3abc for (2,-5,3) | PASS |
| ACT Ch3 third angle | PASS |
| ACT Ch3 exterior at C | PASS |
| ACT Ch3 9-12-15 right triangle | PASS |
| ACT Ch3 perimeter of larger | PASS |
| ACT Ch4 parts of 6 in 2:3 | PASS |
| ACT Ch4 4-5-6 satisfies triangle inequality | PASS |
| ACT Ch5 roots of 3x²-2x-1 | PASS |
| ACT Ch5 1/α+1/β | PASS |
| ACT Ch5 sum/product of 2±√3 | PASS |
| ACT Ch6 3x-5<2x+1 -> x<6 | PASS |
| ACT Ch6 x²-x-6≥0 outside [-2,3] | PASS |
| ACT Ch6 |2x-3|<=5 -> [-1,4] | PASS |
| ACT Ch7 S6 | PASS |
| ACT Ch7 1/3+1/9+... | PASS |
| ACT Ch7 0.4545... = 5/11 | PASS |
| ACT Ch8 135° in radians | PASS |
| ACT Ch8 5π/6 in degrees | PASS |
| ACT Ch8 5-12-13 triangle | PASS |
| ACT Ch8 sin2θ/(1+cos2θ)=tanθ | PASS |
| ACT Ch9 log3(81), log2(1/8), log5(1) | PASS |
| ACT Ch9 5^(x+1)=125 -> x | PASS |
| ACT Ch9 log2 16 + log2 4 - log2 8 | PASS |
| ACT Ch10 (x-2)^5 coefficients | PASS |
| ACT Ch10 x-free term of (x+2/x²)^6 | PASS |
| ACT Ch10 coeff x^4 of (1+2x)^7 | PASS |
| ACT Ch11 distance A(2,-3) B(-1,1) | PASS |
| ACT Ch11 line through (3,-2) slope 4 | PASS |
| ACT Ch11 intercepts | PASS |
| ACT Ch11 area of O(0,0) A(5,0) B(0,4) | PASS |
| ACT Ch12 |3i-4j| | PASS |
| ACT Ch12 (2,3)·(3,-2) | PASS |
| ACT Ch12 parallel (1,2),(2,k) -> k | PASS |
| ACT Ch13 cuboid V and surface | PASS |
| ACT Ch13 cylinder V and CSA r=7 h=10 | PASS |
| ACT Ch13 sphere r=6 V and surface | PASS |
| ACT Ch14 P(prime) and P(>4) | PASS |
| ACT Ch14 P(exactly one head) | PASS |
| ACT Ch14 P(red or king) | PASS |
| UDV Ch7 t10 of -1+1/2-... | PASS |
| UDV Ch7 1/2^9 = 1/512 | PASS |
| UDV Ch7 S∞ of -1+1/2-... | PASS |
| UDV Ch7 r and S7 of 1+3+9+... | PASS |
| UDV Ch7 U10 = (1-(-1)^10)/2 | PASS |
| UDV Ch7 t12 of 6+3+3/2 | PASS |
| UDV Ch7 S∞ of 6+3+3/2 | PASS |
| UDV Ch7 general term 1/5+3/25+9/125 | PASS |
| UDV Ch7 S∞ of 1+1/2+1/4 | PASS |
| UDV Ch7 denominators n²+1 | PASS |
| UDV Ch7 U11, U20 of (2-(-1)^n)/2 | PASS |
| UDV Ch7 S10 of that series | PASS |
| UDV Ch7 (2n-1)th term of 3-3+3-... | PASS |
| UDV Ch8 AB² for AC=4, BC=3, 120° | PASS |
| UDV Ch8 √37 ≈ 6.08 | PASS |
| UDV Ch8 cot210° | PASS |
| UDV Ch8 sin(-330°) | PASS |
| UDV Ch8 cosθ = 5/13 for legs 5,12 | PASS |
| UDV Ch8 projection 5cot60° | PASS |
| UDV Ch8 20x = 90 - 10x -> x | PASS |
| UDV Ch8 cos(-θ)+tan(-θ) for θ=30° | PASS |
| UDV Ch8 cosθ+sinθ=√2 -> θ = π/4 | PASS |
| CQ2 Ch2 domain √(2x-5) | PASS |
| CQ2 Ch2 identity (a+b+c)(p+q+r)=pa+qb+rc | PASS |
| CQ2 Ch2 partial fractions y²/(y²-49) | PASS |
| CQ2 Ch3 nine-point circle area | PASS |
| CQ2 Ch3 sum of squares of medians = (3/4)Σa² | PASS |
| CQ2 Ch3 QM² = PM·RM | PASS |
| CQ2 Ch7 2·8^p = 4^(p+4) at p=7 | PASS |
| CQ2 Ch7 S∞ of 1/(8x+1)+... at x=0.5 | PASS |
| CQ2 Ch7 R=2^(2/3) -> y=±2 | PASS |
| CQ2 Ch9 27^(2x)=81^y -> x/y | PASS |
| CQ2 Ch9 3f(0)+3g(0) | PASS |
| CQ2 Ch9 h(x)=g/f = 3^(x+1) | PASS |
| CQ2 Ch10 log product | PASS |
| CQ2 Ch10 (1.995)^7 by three terms | PASS |
| CQ2 Ch10 three-term error < 0.01 | PASS |
| CQ2 Ch10 15/16 = (5/2)x^-3 -> 3x³ | PASS |
| CQ2 Ch12 AC = (4/3)AM + (2/3)BN | PASS |
| CQ2 Ch12 AM+BN+CS = 0 | PASS |
| CQ2 Ch12 4³+5³+7³ | PASS |
| CQ2 Ch12 cylinder CSA | PASS |
| CQ2 Ch13 sphere r=5 volume | PASS |
| CQ2 Ch13 cone total surface (r6,h8,l10) | PASS |
| CQ2 Ch13 cone volume | PASS |
| CQ2 Ch14 P(not even) | PASS |
| CQ2 Ch14 P(multiple of 5 or odd) | PASS |
| CQ2 Ch14 P(at most 3 tails in 4 tosses) | PASS |
| MCQ22 Ch2 leading+constant | PASS |
| MCQ22 Ch2 factor (x+1) -> k | PASS |
| MCQ23 Ch2 partial fraction A, B | PASS |
| MCQ23 Ch2 factor (x+2) -> b | PASS |
| MCQ22 Ch3 medians 6,8,10 | PASS |
| MCQ23 Ch3 nine-point r=10 -> area | PASS |
| MCQ23 Ch3 nine-point circumference 2π -> area | PASS |
| MCQ22 Ch7 U4 = (-1-(-1)^4)/2 | PASS |
| MCQ22 Ch7 S∞ of 3+0.3+0.03 | PASS |
| MCQ23 Ch7 S∞ of 16-4+1-... | PASS |
| MCQ23 Ch9 domain of log_a x | PASS |
| MCQ23 Ch9 2^(y+3)+2^(y+1)=320 -> y | PASS |
| MCQ22 Ch9 log5 25 + log25 5 | PASS |
| MCQ23 Ch9 log_(√27) x = 4 -> x | PASS |
| MCQ22 Ch10 (x-1/x)^6 x-free term | PASS |
| MCQ22 Ch10 3rd term of (x-1/x)^6 | PASS |
| MCQ23 Ch10 0! and C(5,2), C(4,3) | PASS |
| MCQ22 Ch8 wheel 120π/12 -> diameter | PASS |
| MCQ22 Ch8 -576° quadrant | PASS |
| MCQ22 Ch8 secθ values: cos(5π/6), cos(7π/6), cos(2π/3) | PASS |
| MCQ23 Ch8 cosecθ=-5/3, cosθ>0 | PASS |
| MCQ23 Ch8 cot²θ = 16/9 not 16/25 | PASS |
| MCQ23 Ch8 tan(A+B) for 30°,30° | PASS |
| MCQ22 Ch8 arc s = 2.5·π/3 | PASS |
| MCQ23 Ch8 largest angle 3:4:5 | PASS |
| MCQ23 Ch8 largest angle 1:2:3 | PASS |
| MCQ23 Ch8 clock 1:20 | PASS |
| MCQ22 Ch8 sin(3π/2)+cos(3π/2) | PASS |
| MCQ22 Ch8 circumference of d=14 | PASS |
| MCQ22 Ch11 slope, distance, equation sign | PASS |
| MCQ22 Ch11 product of slopes | PASS |
| MCQ22 Ch11 line through P(-3,4) | PASS |
| MCQ23 Ch11 slope of 5x+4y=9 | PASS |
| MCQ23 Ch11 line through (3,4) slope -3 | PASS |
| MCQ23 Ch11 area of triangle | PASS |
| MCQ23 Ch11 perpendicular -> m | PASS |
| MCQ22 Ch14 P(prime on die) | PASS |
| MCQ22 Ch14 P(banana) | PASS |
| MCQ22 Ch14 P(not mango) | PASS |
| MCQ22 Ch14 P(prime or multiple of 3) | PASS |
