"""Generate mathematically accurate diagrams with Pillow (matplotlib is broken
in this container). Output: ../diagrams/*.png at 2400x1350 (16:9).
"""

import math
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


if __name__ == "__main__":
    for fn in (right_triangle, exterior_angle, triangle_construction, angle_bisector,
               coordinate_line, unit_circle, sine_graph, solids):
        print(fn.__name__, "->", fn())
