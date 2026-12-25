"""Generate mathematically accurate diagrams with Pillow (matplotlib is broken
in this container). Output: ../diagrams/*.png at 2400x1350 (16:9).
"""

import math
from math import comb
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "diagrams")
os.makedirs(OUT, exist_ok=True)

S = 2  # supersample factor
W, H = 2400, 1350
BG = (248, 250, 252)
INK = (30, 41, 59)
HEAD = (15, 23, 42)
ROYAL = (37, 99, 235)
CYAN = (34, 199, 214)
GOLD = (245, 158, 11)
GREEN = (5, 150, 105)
RED = (220, 38, 38)
BORDER = (203, 213, 225)
WHITE = (255, 255, 255)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(FB if bold else FR, size * S)


class Fig:
    def __init__(self, w=W, h=H):
        self.img = Image.new("RGB", (w * S, h * S), BG)
        self.d = ImageDraw.Draw(self.img)
        self.w, self.h = w, h

    def line(self, p, q, color=INK, width=4, dash=None):
        p = (p[0] * S, p[1] * S)
        q = (q[0] * S, q[1] * S)
        if dash:
            self._dash(p, q, color, width, dash)
        else:
            self.d.line([p, q], fill=color, width=width * S)

    def _dash(self, p, q, color, width, dash):
        dx, dy = q[0] - p[0], q[1] - p[1]
        dist = math.hypot(dx, dy)
        if dist == 0:
            return
        ux, uy = dx / dist, dy / dist
        n = int(dist // (dash * S)) + 1
        for i in range(0, n, 2):
            a = (p[0] + ux * i * dash * S, p[1] + uy * i * dash * S)
            b = (p[0] + ux * min((i + 1) * dash * S, dist), p[1] + uy * min((i + 1) * dash * S, dist))
            self.d.line([a, b], fill=color, width=width * S)

    def poly(self, pts, outline=ROYAL, width=4, fill=None):
        P = [(x * S, y * S) for x, y in pts]
        if fill:
            self.d.polygon(P, fill=fill)
        if outline:
            self.d.line(P + [P[0]], fill=outline, width=width * S, joint="curve")

    def circle(self, c, r, outline=ROYAL, width=4, fill=None):
        box = [(c[0] - r) * S, (c[1] - r) * S, (c[0] + r) * S, (c[1] + r) * S]
        if fill:
            self.d.ellipse(box, fill=fill)
        if outline:
            self.d.ellipse(box, outline=outline, width=width * S)

    def ellipse(self, box, outline=ROYAL, width=4, fill=None):
        b = [box[0] * S, box[1] * S, box[2] * S, box[3] * S]
        if fill:
            self.d.ellipse(b, fill=fill)
        if outline:
            self.d.ellipse(b, outline=outline, width=width * S)

    def arc(self, c, r, a0, a1, color=GOLD, width=3, dash=None):
        box = [(c[0] - r) * S, (c[1] - r) * S, (c[0] + r) * S, (c[1] + r) * S]
        self.d.arc(box, a0, a1, fill=color, width=width * S)

    def text(self, p, s, size=40, color=INK, anchor="mm", bold=True):
        self.d.text((p[0] * S, p[1] * S), s, font=font(size, bold), fill=color, anchor=anchor)

    def dot(self, p, r=8, color=ROYAL):
        self.circle(p, r, outline=color, fill=color, width=1)

    def title(self, s):
        self.text((90, 90), s, size=52, color=HEAD, anchor="lm")
        self.line((90, 150), (700, 150), CYAN, 6)

    def save(self, name):
        img = self.img.resize((self.w, self.h), Image.LANCZOS)
        path = os.path.join(OUT, name)
        img.save(path, "PNG")
        return path


def right_triangle():
    f = Fig()
    f.title("Right triangle 3-4-5")
    B, C, A = (500, 1050), (1300, 1050), (500, 450)
    f.poly([A, B, C], ROYAL, 6, (219, 234, 254))
    # right-angle box at B
    s = 55
    f.poly([(B[0], B[1] - s), (B[0] + s, B[1] - s), (B[0] + s, B[1])], GOLD, 4)
    f.text((B[0] - 45, B[1] - 40), "B", 46)
    f.text((A[0] - 40, A[1] - 40), "A", 46)
    f.text((C[0] + 30, C[1] + 35), "C", 46)
    f.text((B[0] + 70, 1000), "base = 3", 40, GREEN)
    f.text((405, (B[1] + A[1]) / 2), "4", 48, GREEN, anchor="rm")
    f.text((980, 700), "hypotenuse = 5", 42, ROYAL)
    f.text((700, 1220), "a² + b² = c²  →  3² + 4² = 5²", 44, HEAD)
    return f.save("right_triangle.png")


def exterior_angle():
    f = Fig()
    f.title("Exterior angle of a triangle")
    A, B, C, D = (700, 400), (450, 1000), (1250, 1000), (1900, 1000)
    f.poly([A, B, C], ROYAL, 6, (219, 234, 254))
    f.line(C, D, INK, 5)
    f.arc(C, 150, 200, 250, RED, 5)          # interior angle at C
    f.arc(C, 210, 290, 360, GOLD, 6)         # exterior angle ACD
    for p, s, off in ((A, "A", (-40, -40)), (B, "B", (-40, 30)), (C, "C", (10, 35)), (D, "D", (30, 30))):
        f.text((p[0] + off[0], p[1] + off[1]), s, 46)
    f.text((1330, 880), "exterior", 34, GOLD)
    f.text((980, 880), "C", 34, RED)
    f.text((650, 1220), "∠ACD = ∠ABC + ∠BAC", 46, HEAD)
    return f.save("exterior_angle.png")


def triangle_construction():
    f = Fig()
    f.title("Construct triangle 5-6-7 and its circumcircle")
    B, C = (560, 980), (1240, 980)
    scale = 97.0
    AB, AC = 5, 6
    x = (AB ** 2 + 7 ** 2 - AC ** 2) / (2 * 7)
    y = math.sqrt(AB ** 2 - x ** 2)
    A = (B[0] + x * scale, B[1] - y * scale)
    # construction arcs
    f.arc(B, AB * scale, 0, 360, CYAN, 3, dash=14)
    f.arc(C, AC * scale, 0, 360, CYAN, 3, dash=14)
    f.poly([A, B, C], ROYAL, 6, (219, 234, 254))
    # circumcircle
    cx = (B[0] + C[0]) / 2
    cy = B[1] - ((x - 3.5) ** 2 + y ** 2 - 3.5 ** 2) / (2 * y) * scale * -1
    # compute properly: solve equidistance numerically
    px, py = x, y
    R = (px * px + py * py) / (2 * py)
    cx, cy = (B[0] + C[0]) / 2, B[1] - (R - 0.0) * 0  # placeholder
    # circumcentre in math coords relative to B: X=3.5, Y=(px^2+py^2-7*px)/(2*py)
    Xc = 3.5
    Yc = (px * px + py * py - 7 * px) / (2 * py)
    CC = (B[0] + Xc * scale, B[1] - Yc * scale)
    Rr = math.hypot(Xc, Yc) * scale
    f.circle(CC, Rr, GREEN, 4)
    for p, s, off in ((A, "A", (0, -45)), (B, "B", (-40, 35)), (C, "C", (35, 35)), (CC, "O", (30, -20))):
        f.text((p[0] + off[0], p[1] + off[1]), s, 44)
        f.dot(p, 8, ROYAL if s != "O" else GREEN)
    f.text((900, 1130), "BC = 7, AB = 5, AC = 6", 38, HEAD)
    f.text((900, 1200), "arcs 5 cm from B and 6 cm from C meet at A", 32, INK, bold=False)
    return f.save("triangle_construction.png")


def angle_bisector():
    f = Fig()
    f.title("Construct 60° and bisect it to 30°")
    O = (520, 1050)
    L = 1150
    f.line((O[0] - 60, O[1]), (O[0] + L, O[1]), HEAD, 6)
    a60 = math.radians(60)
    P = (O[0] + L * math.cos(a60), O[1] - L * math.sin(a60))
    f.line(O, P, ROYAL, 6)
    a30 = math.radians(30)
    Q = (O[0] + L * math.cos(a30), O[1] - L * math.sin(a30))
    f.line(O, Q, GREEN, 4, dash=18)
    f.arc(O, 330, 270, 330, CYAN, 4)
    f.arc(O, 420, 300, 330, GOLD, 5)
    f.text((O[0] + 380, O[1] - 130), "30°", 40, GREEN)
    f.text((O[0] + 300, O[1] - 330), "60°", 40, ROYAL)
    f.text((O[0] - 45, O[1] + 40), "O", 44)
    f.text((900, 1220), "same radius arc → bisect the arc span", 34, INK, bold=False)
    return f.save("angle_bisector.png")


def coordinate_line():
    f = Fig()
    f.title("Straight line and triangle in coordinates")
    ox, oy = 480, 1080
    ux = uy = 78.0
    # grid
    for i in range(0, 12):
        f.line((ox + i * ux, oy), (ox + i * ux, oy - 9 * uy), BORDER, 2)
        f.line((ox, oy - i * uy), (ox + 11 * ux, oy - i * uy), BORDER, 2)
    f.line((ox - 30, oy), (ox + 11 * ux, oy), HEAD, 5)
    f.line((ox, oy + 30), (ox, oy - 9 * uy - 30), HEAD, 5)
    f.text((ox + 11 * ux - 10, oy + 45), "x", 40, HEAD)
    f.text((ox - 50, oy - 9 * uy - 40), "y", 40, HEAD)
    pts = {"A": (1, 2), "B": (5, 6), "C": (2, 8)}
    P = {k: (ox + v[0] * ux, oy - v[1] * uy) for k, v in pts.items()}
    f.poly([P["A"], P["B"], P["C"]], ROYAL, 5, (219, 234, 254))
    # line y = x + 1 from x=-1..9
    f.line((ox - 1 * ux, oy - 0 * uy), (ox + 9 * ux, oy - 10 * uy), GREEN, 5)
    for k, p in P.items():
        f.dot(p, 9, ROYAL)
        f.text((p[0] + 30, p[1] - 30), k, 44)
        f.text((p[0] + 30, p[1] + 34), "(%d,%d)" % pts[k], 26, INK, bold=False)
    f.text((1750, 1000), "A(1,2), B(5,6), C(2,8)", 34)
    f.text((1750, 1060), "AB: y = x + 1", 34, GREEN)
    f.text((1750, 1120), "Area(ABC) = 10", 34, ROYAL)
    return f.save("coordinate_line.png")


def unit_circle():
    f = Fig()
    f.title("Unit circle: sin θ and cos θ")
    C = (1180, 740)
    R = 430
    f.circle(C, R, BORDER, 3)
    f.line((C[0] - R - 60, C[1]), (C[0] + R + 60, C[1]), HEAD, 4)
    f.line((C[0], C[1] + R + 60), (C[0], C[1] - R - 60), HEAD, 4)
    th = math.radians(35)
    P = (C[0] + R * math.cos(th), C[1] - R * math.sin(th))
    f.line(C, P, ROYAL, 6)
    f.line(P, (P[0], C[1]), CYAN, 4, dash=14)
    f.line(C, (P[0], C[1]), GREEN, 5)
    f.arc(C, 120, 0, -35, GOLD, 5)
    f.text((C[0] + 175, C[1] - 55), "θ", 40, GOLD)
    f.text((P[0] + 20, (P[1] + C[1]) / 2), "sin θ", 34, CYAN, anchor="lm")
    f.text(((C[0] + P[0]) / 2, C[1] + 45), "cos θ", 34, GREEN)
    f.text((P[0] + 25, P[1] - 25), "P(cos θ, sin θ)", 30, ROYAL, anchor="lm")
    f.text((900, 1250), "sin²θ + cos²θ = 1", 46, HEAD)
    return f.save("unit_circle.png")


def sine_graph():
    f = Fig()
    f.title("Graph of y = sin x")
    ox, oy = 420, 720
    ux = 250.0
    uy = 330.0
    f.line((ox - 40, oy), (ox + 7 * ux, oy), HEAD, 5)
    f.line((ox, oy + 80), (ox, oy - 1.4 * uy), HEAD, 5)
    f.text((ox + 7 * ux - 20, oy + 55), "x", 38, HEAD)
    f.text((ox - 45, oy - 1.4 * uy - 30), "y", 38, HEAD)
    pts = []
    N = 400
    for i in range(N + 1):
        xv = (2 * math.pi) * i / N
        pts.append((ox + xv * ux / (math.pi / 1) * 0.5, oy - math.sin(xv) * uy))
    # x mapping: 2π over 7*ux -> use scale
    pts = []
    for i in range(N + 1):
        xv = (2 * math.pi) * i / N
        pts.append((ox + (xv / (2 * math.pi)) * 7 * ux, oy - math.sin(xv) * uy))
    f.d.line([(p[0] * S, p[1] * S) for p in pts], fill=ROYAL, width=5 * S, joint="curve")
    for k in range(5):
        xv = k * math.pi / 2
        px = ox + (xv / (2 * math.pi)) * 7 * ux
        f.text((px, oy + 40), ["0", "π/2", "π", "3π/2", "2π"][k], 30, HEAD)
    for yy, lab in ((-1, "-1"), (1, "1")):
        f.line((ox - 14, oy - yy * uy), (ox + 7 * ux, oy - yy * uy), BORDER, 2)
        f.text((ox - 45, oy - yy * uy), lab, 30, HEAD)
    f.text((1500, 300), "max 1, min −1", 34, GREEN)
    f.text((1500, 360), "period 2π", 34, GREEN)
    return f.save("sine_graph.png")


def solids():
    f = Fig()
    f.title("Common solids")
    # cube
    x, y, s = 250, 620, 250
    off = 90
    f.poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], ROYAL, 5, (219, 234, 254))
    f.poly([(x, y), (x + off, y - off), (x + s + off, y - off), (x + s, y)], ROYAL, 5, (191, 219, 254))
    f.poly([(x + s, y), (x + s + off, y - off), (x + s + off, y + s - off), (x + s, y + s)], ROYAL, 5, (147, 197, 253))
    f.text((x + s / 2, y + s + 60), "Cube  V = a³", 34, HEAD)
    # cylinder
    cx = 900
    f.ellipse((cx - 140, 320, cx + 140, 400), CYAN, 5, (207, 250, 254))
    f.line((cx - 140, 360), (cx - 140, 790), CYAN, 5)
    f.line((cx + 140, 360), (cx + 140, 790), CYAN, 5)
    f.ellipse((cx - 140, 750, cx + 140, 830), CYAN, 5, (207, 250, 254))
    f.text((cx, 900), "Cylinder  V = πr²h", 34, HEAD)
    # cone
    kx = 1530
    f.ellipse((kx - 150, 750, kx + 150, 830), GOLD, 5, (254, 243, 199))
    f.line((kx, 280), (kx - 150, 790), GOLD, 5)
    f.line((kx, 280), (kx + 150, 790), GOLD, 5)
    f.text((kx, 900), "Cone  V = ⅓πr²h", 34, HEAD)
    # sphere
    sx = 2100
    f.circle((sx, 570), 150, GREEN, 5, (209, 250, 229))
    f.arc((sx, 570), 150, 0, 360, GREEN, 3)
    f.ellipse((sx - 150, 500, sx + 150, 640), GREEN, 3)
    f.text((sx, 900), "Sphere  V = 4/3 πr³", 34, HEAD)
    return f.save("solids.png")



def arrow(f, p, q, color=ROYAL, width=6, head=26):
    f.line(p, q, color, width)
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    for s in (+1, -1):
        a = ang + s * math.radians(24)
        f.poly([q, (q[0] - head * math.cos(a), q[1] - head * math.sin(a)),
                (q[0] - head * math.cos(ang) * 0.1, q[1] - head * math.sin(ang) * 0.1)],
               color, 1, color)


def venn_sets():
    f = Fig()
    f.title("Union and intersection of two sets")
    f.circle((960, 660), 330, ROYAL, 5, (219, 234, 254))
    f.circle((1440, 660), 330, CYAN, 5, (207, 250, 254))
    f.text((820, 470), "A", 52, ROYAL)
    f.text((1580, 470), "B", 52, CYAN)
    f.text((860, 660), "60", 54, INK)
    f.text((1200, 660), "15", 54, GREEN)
    f.text((1540, 660), "35", 54, INK)
    f.text((1200, 1080), "n(A∪B) = 60 + 35 − 15 = 80", 48, HEAD)
    return f.save("venn_sets.png")


def circle_theorems():
    f = Fig()
    f.title("Central angle = 2 × inscribed angle")
    O = (1200, 700)
    R = 400
    f.circle(O, R, BORDER, 4)
    A = (O[0] + R * math.cos(math.radians(205)), O[1] - R * math.sin(math.radians(205)))
    B = (O[0] + R * math.cos(math.radians(335)), O[1] - R * math.sin(math.radians(335)))
    P = (O[0], O[1] - R)
    f.poly([A, O, B], ROYAL, 4)
    f.poly([A, P, B], GREEN, 4)
    f.arc(O, 120, 205, 335, GOLD, 5)
    f.dot(O, 9, ROYAL); f.dot(A, 9); f.dot(B, 9); f.dot(P, 9, GREEN)
    f.text((O[0] - 40, O[1] + 45), "O", 44)
    f.text((A[0] - 55, A[1] + 30), "A", 44)
    f.text((B[0] + 20, B[1] + 30), "B", 44)
    f.text((P[0] - 15, P[1] - 55), "P", 44)
    f.text((1180, 900), "∠AOB", 32, ROYAL)
    f.text((1180, 560), "∠APB", 32, GREEN)
    f.text((1200, 1200), "∠AOB = 2∠APB", 46, HEAD)
    return f.save("circle_theorems.png")


def quadratic_parabola():
    f = Fig()
    f.title("Graph of y = x² − 5x + 6")
    ox, oy, u = 620, 900, 150.0
    f.line((ox - 40, oy), (ox + 5.4 * u, oy), HEAD, 4)
    f.line((ox, oy + 60), (ox, oy - 3.4 * u), HEAD, 4)
    f.text((ox + 5.4 * u - 10, oy + 45), "x", 34)
    f.text((ox - 40, oy - 3.4 * u - 30), "y", 34)
    pts = []
    N = 300
    for i in range(N + 1):
        x = 0.5 + (4.6 - 0.5) * i / N
        y = x * x - 5 * x + 6
        pts.append((ox + x * u, oy - y * u))
    f.d.line([(p[0] * S, p[1] * S) for p in pts], fill=ROYAL, width=6 * S, joint="curve")
    for r in (2, 3):
        f.dot((ox + r * u, oy), 10, GREEN)
        f.text((ox + r * u, oy + 45), str(r), 34, GREEN)
    vx, vy = 2.5, 2.5 * 2.5 - 5 * 2.5 + 6
    f.dot((ox + vx * u, oy - vy * u), 9, GOLD)

    f.text((1500, 520), "roots: x = 2, 3", 34, GREEN)
    f.text((1500, 580), "vertex (2.5, −0.25)", 30, GOLD)
    f.text((1500, 640), "opens upward (a > 0)", 30, INK, bold=False)
    return f.save("quadratic_parabola.png")


def inequality_line():
    f = Fig()
    f.title("Solution set of x² − 5x + 6 < 0")
    y = 700
    x0, step = 480, 230
    f.line((x0 - 80, y), (x0 + 6.2 * step, y), HEAD, 6)
    for i in range(0, 6):
        f.line((x0 + i * step, y - 18), (x0 + i * step, y + 18), HEAD, 5)
        f.text((x0 + i * step, y + 60), str(i), 34)
    f.line((x0 + 2 * step, y), (x0 + 3 * step, y), GREEN, 14)
    f.circle((x0 + 2 * step, y), 15, GREEN, 5, WHITE)
    f.circle((x0 + 3 * step, y), 15, GREEN, 5, WHITE)
    f.text((x0 + 2.5 * step, y - 90), "(2, 3)", 40, GREEN)
    f.text((1200, 1050), "open circles: 2 and 3 excluded", 34, INK, bold=False)
    f.text((1200, 1150), "2 < x < 3", 48, HEAD)
    return f.save("inequality_line.png")


def exp_log_graphs():
    f = Fig()
    f.title("y = 2ˣ and y = log₂x are inverses")
    # left panel: 2^x
    ox, oy, u = 500, 950, 130.0
    f.line((ox - 40, oy), (ox + 3.4 * u, oy), HEAD, 4)
    f.line((ox, oy + 60), (ox, oy - 3.2 * u), HEAD, 4)
    pts = [(ox + x * u / 2, oy - (2 ** x) * u / 2) for x in
           [i / 40 - 3 for i in range(0, 200)]]
    pts = [(ox + (i / 40 - 3) * u / 2, oy - (2 ** (i / 40 - 3)) * u / 2) for i in range(0, 200)]
    pts = [(p[0], max(p[1], oy - 3.1 * u)) for p in pts]
    f.d.line([(p[0] * S, p[1] * S) for p in pts], fill=ROYAL, width=5 * S, joint="curve")
    f.text((ox + 1.4 * u, oy - 2.7 * u), "y = 2ˣ", 34, ROYAL)
    # right panel: log2 x
    ox2 = 1450
    f.line((ox2 - 40, oy), (ox2 + 3.4 * u, oy), HEAD, 4)
    f.line((ox2, oy + 60), (ox2, oy - 3.2 * u), HEAD, 4)
    pts2 = []
    for i in range(1, 400):
        x = i * 9 / 399
        y = math.log2(x) if x > 0 else None
        if y is None or abs(y) > 3.1:
            continue
        pts2.append((ox2 + x * u / 2, oy - y * u / 2))
    f.d.line([(p[0] * S, p[1] * S) for p in pts2], fill=CYAN, width=5 * S, joint="curve")
    f.text((ox2 + 2.0 * u, oy - 2.0 * u), "y = log₂x", 34, CYAN)
    f.text((1200, 1250), "swap x and y → reflection in y = x", 30, INK, bold=False)
    return f.save("exp_log_graphs.png")


def pascal_triangle():
    f = Fig()
    f.title("Pascal's triangle (binomial coefficients)")
    rows = 6
    for n in range(rows):
        vals = [comb(n, r) for r in range(n + 1)]
        y = 330 + n * 150
        total = len(vals)
        for k, v in enumerate(vals):
            x = 1200 + (k - (total - 1) / 2) * 190
            f.circle((x, y), 62, ROYAL if v % 2 else CYAN, 4, (219, 234, 254))
            f.text((x, y), str(v), 34, INK)
    f.text((1200, 1250), "(a + b)⁴ = a⁴ + 4a³b + 6a²b² + 4ab³ + b⁴", 36, HEAD)
    return f.save("pascal_triangle.png")


def vector_addition():
    f = Fig()
    f.title("Triangle law of vector addition")
    O, A, B = (520, 1000), (1180, 700), (1760, 1000)
    arrow(f, O, A, ROYAL, 7)
    arrow(f, A, B, GREEN, 7)
    arrow(f, O, B, GOLD, 7)
    f.text((O[0] - 30, O[1] + 45), "O", 42)
    f.text((A[0] - 10, A[1] - 60), "A", 42)
    f.text((B[0] + 15, B[1] + 45), "B", 42)
    f.text((790, 790), "a", 46, ROYAL)
    f.text((1500, 790), "b", 46, GREEN)
    f.text((1120, 1050), "a + b", 46, GOLD)
    f.text((1200, 1250), "a = 3i + 4j, |a| = √(3² + 4²) = 5", 34, HEAD)
    return f.save("vector_addition.png")


def probability_tree():
    f = Fig()
    f.title("Two coin tosses: probability tree")
    root = (420, 675)
    L1 = [(900, 430), (900, 920)]
    L2 = [(1420, 300), (1420, 560), (1420, 790), (1420, 1050)]
    for i, p1 in enumerate(L1):
        f.line(root, p1, ROYAL, 4)
        f.text(((root[0] + p1[0]) / 2 - 20, (root[1] + p1[1]) / 2 - 40), ["1/2", "1/2"][i], 34, ROYAL)
    for i, p1 in enumerate(L1):
        for j in range(2):
            p2 = L2[i * 2 + j]
            f.line(p1, p2, GREEN, 4)
            f.text(((p1[0] + p2[0]) / 2 - 25, (p1[1] + p2[1]) / 2 - 35), "1/2", 32, GREEN)
    labels = ["HH  1/4", "HT  1/4", "TH  1/4", "TT  1/4"]
    for p2, lab in zip(L2, labels):
        f.text((p2[0] + 70, p2[1]), lab, 36, HEAD, anchor="lm")
    f.text((root[0] - 20, root[1] + 55), "start", 30, INK)
    f.text((1200, 1250), "P(two heads) = 1/2 × 1/2 = 1/4", 36, HEAD)
    return f.save("probability_tree.png")


def series_convergence():
    f = Fig()
    f.title("1 + 1/2 + 1/4 + … converges to 2")
    y = 760
    x0, u = 400, 560.0
    f.line((x0 - 60, y), (x0 + 2.4 * u, y), HEAD, 6)
    for v, lab in ((0, "0"), (1, "1"), (2, "2")):
        f.line((x0 + v * u, y - 20), (x0 + v * u, y + 20), HEAD, 5)
        f.text((x0 + v * u, y + 60), lab, 36)
    partial = 1.0
    term = 0.5
    for i in range(5):
        px = x0 + partial * u
        f.circle((px, y), 18, ROYAL, 5, WHITE)
        f.text((px, y - 70), "%g" % round(partial, 4), 26, ROYAL)
        partial += term
        term /= 2
    arrow(f, (x0 + 1.95 * u, y + 150), (x0 + 2.0 * u, y + 40), GOLD, 5, 22)
    f.text((1200, 1080), "partial sums: 1, 1.5, 1.75, 1.875, …", 34, INK)
    f.text((1200, 1180), "S∞ = a/(1 − r) = 1/(1 − ½) = 2", 40, HEAD)
    return f.save("series_convergence.png")



def square_identity():
    f = Fig()
    f.title("(a + b)² = a² + 2ab + b²")
    x0, y0 = 620, 1120
    a, b = 520.0, 300.0
    f.poly([(x0, y0), (x0 + a + b, y0), (x0 + a + b, y0 - a - b), (x0, y0 - a - b)],
           HEAD, 5, WHITE)
    f.poly([(x0, y0), (x0 + a, y0), (x0 + a, y0 - a), (x0, y0 - a)], ROYAL, 4, (219, 234, 254))
    f.poly([(x0 + a, y0 - a), (x0 + a + b, y0 - a), (x0 + a + b, y0 - a - b),
            (x0 + a, y0 - a - b)], CYAN, 4, (207, 250, 254))
    f.poly([(x0 + a, y0), (x0 + a + b, y0), (x0 + a + b, y0 - a), (x0 + a, y0 - a)],
           GOLD, 4, (254, 243, 199))
    f.poly([(x0, y0 - a), (x0 + a, y0 - a), (x0 + a, y0 - a - b), (x0, y0 - a - b)],
           GOLD, 4, (254, 243, 199))
    f.text((x0 + a / 2, y0 - a / 2), "a²", 44, ROYAL)
    f.text((x0 + a + b / 2, y0 - a - b / 2), "b²", 44, CYAN)
    f.text((x0 + a + b / 2, y0 - a / 2), "ab", 40, HEAD)
    f.text((x0 + a / 2, y0 - a - b / 2), "ab", 40, HEAD)
    f.text((x0 + a / 2, y0 + 50), "a", 38)
    f.text((x0 + a + b / 2, y0 + 50), "b", 38)
    f.text((x0 - 45, y0 - a / 2), "a", 38)
    f.text((x0 - 45, y0 - a - b / 2), "b", 38)
    f.text((1500, 500), "big square side a + b", 32, INK, bold=False)
    f.text((1500, 570), "area = (a + b)²", 36, HEAD)
    return f.save("square_identity.png")


def relation_semicircle():
    """x^2 + y^2 = 64 with y >= 0: the vertical-line test on a relation."""
    f = Fig()
    f.title("Relation S: x^2 + y^2 = 64, y >= 0 (upper semicircle)")
    ox, oy = 900, 1050
    ux = uy = 62.0
    for i in range(-10, 11):
        f.line((ox + i * ux, oy), (ox + i * ux, oy - 10 * uy), BORDER, 2)
    for i in range(0, 11):
        f.line((ox - 10 * ux, oy - i * uy), (ox + 10 * ux, oy - i * uy), BORDER, 2)
    f.line((ox - 10 * ux - 40, oy), (ox + 10 * ux + 40, oy), HEAD, 5)
    f.line((ox, oy + 40), (ox, oy - 10 * uy - 40), HEAD, 5)
    f.text((ox + 10 * ux + 70, oy + 30), "x", 40, HEAD)
    f.text((ox + 40, oy - 10 * uy - 70), "y", 40, HEAD)
    r = 8 * ux
    f.arc((ox, oy), r, 180, 360, ROYAL, 6)
    f.dot((ox - r, oy), 9, ROYAL)
    f.dot((ox + r, oy), 9, ROYAL)
    f.text((ox - r - 40, oy + 46), "(-8,0)", 28, INK, bold=False)
    f.text((ox + r + 40, oy + 46), "(8,0)", 28, INK, bold=False)
    f.text((ox - 120, oy - r - 20), "(0,8)", 28, INK, bold=False)
    # vertical-line test at x = 3
    f.line((ox + 3 * ux, oy + 60), (ox + 3 * ux, oy - math.sqrt(64 - 9) * uy - 30),
           GREEN, 4, dash=16)
    f.dot((ox + 3 * ux, oy - math.sqrt(64 - 9) * uy), 10, GREEN)
    f.text((ox + 3 * ux + 190, oy - math.sqrt(64 - 9) * uy - 30),
           "one point per x", 30, GREEN)
    f.text((250, 200), "Domain = [-8, 8]", 40, HEAD)
    f.text((250, 262), "Range = [0, 8]", 40, HEAD)
    f.text((250, 324), "S is a function", 40, GREEN)
    f.text((250, 386), "centre (0,0), radius 8", 32, INK, bold=False)
    return f.save("relation_semicircle.png")


def math_timeline():
    """Six mathematicians from the NCTB biography chapter, on one time line."""
    f = Fig()
    f.title("Six mathematicians of the NCTB biography chapter")
    y = 760
    f.line((200, y), (2200, y), HEAD, 8)
    people = [
        ("Pythagoras", "c. 570-495 BC", "Pythagoras theorem"),
        ("Euclid", "c. 300 BC", "axiomatic geometry"),
        ("Al-Khwarizmi", "c. 780-850", "algebra, al-jabr"),
        ("Descartes", "1596-1650", "coordinates"),
        ("Euler", "1707-1783", "e, i, graphs"),
        ("Ramanujan", "1887-1920", "number theory"),
    ]
    n = len(people)
    for i, (name, life, note) in enumerate(people):
        x = 300 + i * ((2050 - 300) / (n - 1))
        f.line((x, y - 22), (x, y + 22), ROYAL, 6)
        f.dot((x, y), 13, ROYAL)
        if i % 2 == 0:
            f.text((x, y - 130), name, 40, HEAD)
            f.text((x, y - 74), life, 30, ROYAL, bold=False)
            f.text((x, y - 210), note, 28, INK, bold=False)
        else:
            f.text((x, y + 96), name, 40, HEAD)
            f.text((x, y + 150), life, 30, ROYAL, bold=False)
            f.text((x, y + 214), note, 28, INK, bold=False)
    f.text((250, y + 350), "Each name is treated in the chapter with dates, country and",
           32, INK, anchor="lm", bold=False)
    f.text((250, y + 400), "the contribution that still appears in this textbook.",
           32, INK, anchor="lm", bold=False)
    return f.save("math_timeline.png")


if __name__ == "__main__":
    for fn in (right_triangle, exterior_angle, triangle_construction, angle_bisector,
               coordinate_line, unit_circle, sine_graph, solids, venn_sets,
               circle_theorems, quadratic_parabola, inequality_line, exp_log_graphs,
               pascal_triangle, vector_addition, probability_tree, series_convergence,
               square_identity, relation_semicircle,
               math_timeline):
        print(fn.__name__, "->", fn())
