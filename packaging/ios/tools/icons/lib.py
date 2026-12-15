"""Drawing primitives for 3dfusion Studio's own interface icons.

Every icon is a Python function that draws on an `Icon` (a 64 x 64 canvas, y down) and is
registered with `@icon("family/id")`. `make_icons.py` runs them all and writes the SVG files.

The drawings are this project's own work: they are decided from what each command does and are
drawn with the shapes below, never from SolidCraft's icon files, which this code does not read.

The house style ("flat front view"):
  * solids are flat tone shapes without contour lines: three greys, or three accent tones for
    the part that changes. A solid that needs depth is a front view pushed back at 45 degrees
    (`box`, `cyl`), never an isometric cube;
  * line work that sits on the toolbar background uses LINE (`currentColor`), which follows the
    theme; INK is only for details drawn on top of a filled face;
  * the part that carries the meaning (the result, the tool, the arrow) is in A1/A2/A3. The app
    recolours those three per workspace (sketch green, constraints red, surface orange), so the
    meaning must never depend on them being a particular hue;
  * strokes always have round caps and joins. Normal weight is W, light details are THIN.

What the app's icon reader accepts, and so all that is written: <path> with absolute M L C Q A Z,
<circle>, <g clip-path>, <defs><clipPath>, <title>. Paints are `currentColor`, `none` or one of
the colour names below. No transforms, text, styles, gradients or masks.
"""
import math

# Colour roles. The hex values are identifiers the app maps to theme colours, not literal colours.
LINE = "currentColor"  # neutral line work on the background: dark in light themes, light in dark ones
INK = "#34465b"  # dark detail on top of a filled face only (it stays dark in dark themes)
P1 = "#e2e8ef"  # passive grey, lightest (very faint on a light background: use beside P2/P3)
P2 = "#b8c3cf"  # passive grey, middle
P3 = "#8e9faf"  # passive grey, darkest
A1 = "#b9ddf8"  # accent, palest
A2 = "#328bd3"  # accent, middle
A3 = "#236ead"  # accent, strongest: strokes, arrows
GUIDE = "#6f879c"  # construction lines, dashes, reference dots
GAP = "#ffffff"  # an eraser, not white: clears what was drawn before it to transparency
# Second and third part colours, for the few icons that show several parts at once.
O1, O2, O3 = "#f1d2af", "#c06f00", "#a45000"
Y1, Y2, Y3 = "#e5d99b", "#a28200", "#826700"

MODEL_COLOURS = {INK, P1, P2, P3, A1, A2, A3, GUIDE, GAP, O1, O2, O3, Y1, Y2, Y3}

W = 4.2  # the normal stroke
THIN = 2.6  # light details and guides
NAV = 5.0  # the flat (single colour) family's stroke

REGISTRY = {}


def icon(name):
    """Register a drawing function for `family/id`, e.g. @icon("model/extrude")."""

    def register(fn):
        if name in REGISTRY:
            raise ValueError(f"{name} is drawn twice")
        REGISTRY[name] = fn
        return fn

    return register


def n(v):
    """A number as the SVG subset wants it: plain decimals, no exponent."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pol(cx, cy, r, deg, ry=None):
    """The point at angle `deg` on a circle (or ellipse). 0 is right, 90 is UP, 180 left, 270 down."""
    a = math.radians(deg)
    return (cx + r * math.cos(a), cy - (r if ry is None else ry) * math.sin(a))


def lerp(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def d_poly(pts, close=True):
    d = "M " + " L ".join(f"{n(x)} {n(y)}" for x, y in pts)
    return d + " Z" if close else d


def d_rect(x, y, w, h, r=0):
    r = max(0, min(r, w / 2, h / 2))
    if r == 0:
        return d_poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])
    a = f"A {n(r)} {n(r)} 0 0 1"
    return (
        f"M {n(x + r)} {n(y)} L {n(x + w - r)} {n(y)} {a} {n(x + w)} {n(y + r)} L {n(x + w)} {n(y + h - r)} "
        f"{a} {n(x + w - r)} {n(y + h)} L {n(x + r)} {n(y + h)} {a} {n(x)} {n(y + h - r)} L {n(x)} {n(y + r)} {a} {n(x + r)} {n(y)} Z"
    )


def d_ellipse(cx, cy, rx, ry, rot=0):
    """A whole ellipse; `rot` turns it anticlockwise on screen, in degrees."""
    a = math.radians(-rot)
    p = (cx - rx * math.cos(a), cy - rx * math.sin(a))
    q = (cx + rx * math.cos(a), cy + rx * math.sin(a))
    arc = f"A {n(rx)} {n(ry)} {n(-rot)} 1 0"
    return f"M {n(p[0])} {n(p[1])} {arc} {n(q[0])} {n(q[1])} {arc} {n(p[0])} {n(p[1])} Z"


def d_arc(cx, cy, r, a0, a1, ry=None, move=True):
    """An arc from angle a0 to a1 (degrees, 0 right, 90 up). a1 > a0 runs anticlockwise on screen."""
    span = a1 - a0
    if abs(span) >= 360:
        span = math.copysign(359.9, span)
    parts = []
    start = pol(cx, cy, r, a0, ry)
    if move:
        parts.append(f"M {n(start[0])} {n(start[1])}")
    # In two halves so an arc of exactly 180 degrees is never ambiguous.
    for k in (1, 2):
        e = pol(cx, cy, r, a0 + span * k / 2, ry)
        parts.append(f"A {n(r)} {n(r if ry is None else ry)} 0 0 {0 if span > 0 else 1} {n(e[0])} {n(e[1])}")
    return " ".join(parts)


def d_spline(pts, close=False, tension=0.5):
    """A smooth curve through the points (Catmull-Rom as cubic Beziers)."""
    m = len(pts)
    if m < 3:
        return d_poly(pts, close)

    def at(i):
        return pts[i % m] if close else pts[max(0, min(m - 1, i))]

    d = f"M {n(pts[0][0])} {n(pts[0][1])}"
    for i in range(m if close else m - 1):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        k = tension / 3 * 2
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 2, p1[1] + (p2[1] - p0[1]) * k / 2)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 2, p2[1] - (p3[1] - p1[1]) * k / 2)
        d += f" C {n(c1[0])} {n(c1[1])} {n(c2[0])} {n(c2[1])} {n(p2[0])} {n(p2[1])}"
    return d + " Z" if close else d


def regular(cx, cy, r, sides, rot=90):
    """The corners of a regular polygon; `rot` is the angle of the first corner (90 = pointing up)."""
    return [pol(cx, cy, r, rot + 360 * i / sides) for i in range(sides)]


def star(cx, cy, r, inner, points=5, rot=90):
    return [pol(cx, cy, r if i % 2 == 0 else inner, rot + 180 * i / points) for i in range(points * 2)]


def gear_pts(cx, cy, r, teeth=8, depth=4, rot=0):
    """The outline of a gear with square teeth, as corners."""
    pts = []
    step = 360 / teeth
    for i in range(teeth):
        a = rot + i * step
        pts += [pol(cx, cy, r - depth, a - step * 0.28), pol(cx, cy, r, a - step * 0.16), pol(cx, cy, r, a + step * 0.16), pol(cx, cy, r - depth, a + step * 0.28)]
    return pts


# A small stroke alphabet for the few icons that need a letter or digit (the SVG subset has no text).
# Each glyph is polylines on a 4 wide, 6 tall grid, y down.
_GLYPHS = {
    "A": [[(0, 6), (2, 0), (4, 6)], [(0.8, 4), (3.2, 4)]],
    "B": [[(0, 0), (0, 6), (3, 6), (4, 5), (4, 4), (3, 3), (0, 3)], [(0, 0), (2.6, 0), (3.6, 1), (3.6, 2), (2.6, 3)]],
    "C": [[(4, 1), (3, 0), (1, 0), (0, 1), (0, 5), (1, 6), (3, 6), (4, 5)]],
    "D": [[(0, 0), (0, 6), (2.4, 6), (4, 4.4), (4, 1.6), (2.4, 0), (0, 0)]],
    "E": [[(4, 0), (0, 0), (0, 6), (4, 6)], [(0, 3), (3, 3)]],
    "F": [[(4, 0), (0, 0), (0, 6)], [(0, 3), (3, 3)]],
    "G": [[(4, 1), (3, 0), (1, 0), (0, 1), (0, 5), (1, 6), (3, 6), (4, 5), (4, 3.2), (2.2, 3.2)]],
    "H": [[(0, 0), (0, 6)], [(4, 0), (4, 6)], [(0, 3), (4, 3)]],
    "I": [[(2, 0), (2, 6)], [(0.8, 0), (3.2, 0)], [(0.8, 6), (3.2, 6)]],
    "J": [[(3.6, 0), (3.6, 5), (2.6, 6), (1, 6), (0, 5)]],
    "K": [[(0, 0), (0, 6)], [(4, 0), (0, 3.4)], [(1.4, 2.4), (4, 6)]],
    "L": [[(0, 0), (0, 6), (4, 6)]],
    "M": [[(0, 6), (0, 0), (2, 3.4), (4, 0), (4, 6)]],
    "N": [[(0, 6), (0, 0), (4, 6), (4, 0)]],
    "O": [[(1, 0), (3, 0), (4, 1), (4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0)]],
    "P": [[(0, 6), (0, 0), (3, 0), (4, 1), (4, 2.4), (3, 3.4), (0, 3.4)]],
    "Q": [[(1, 0), (3, 0), (4, 1), (4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0)], [(2.6, 4.4), (4.2, 6.4)]],
    "R": [[(0, 6), (0, 0), (3, 0), (4, 1), (4, 2.4), (3, 3.4), (0, 3.4)], [(2.2, 3.4), (4, 6)]],
    "S": [[(4, 1), (3, 0), (1, 0), (0, 1), (0, 2), (1, 3), (3, 3), (4, 4), (4, 5), (3, 6), (1, 6), (0, 5)]],
    "T": [[(0, 0), (4, 0)], [(2, 0), (2, 6)]],
    "U": [[(0, 0), (0, 5), (1, 6), (3, 6), (4, 5), (4, 0)]],
    "V": [[(0, 0), (2, 6), (4, 0)]],
    "W": [[(0, 0), (1, 6), (2, 2.4), (3, 6), (4, 0)]],
    "X": [[(0, 0), (4, 6)], [(4, 0), (0, 6)]],
    "Y": [[(0, 0), (2, 3), (4, 0)], [(2, 3), (2, 6)]],
    "Z": [[(0, 0), (4, 0), (0, 6), (4, 6)]],
    "0": [[(1, 0), (3, 0), (4, 1), (4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0)]],
    "1": [[(0.8, 1.4), (2.2, 0), (2.2, 6)]],
    "2": [[(0, 1), (1, 0), (3, 0), (4, 1), (4, 2.2), (0, 6), (4, 6)]],
    "3": [[(0, 0.8), (1, 0), (3, 0), (4, 1), (4, 2), (3, 3), (1.6, 3)], [(3, 3), (4, 4), (4, 5), (3, 6), (1, 6), (0, 5.2)]],
    "4": [[(3, 6), (3, 0), (0, 4.2), (4, 4.2)]],
    "5": [[(4, 0), (0.4, 0), (0, 2.8), (3, 2.8), (4, 3.8), (4, 5), (3, 6), (1, 6), (0, 5.2)]],
    "?": [[(0, 1.2), (1, 0), (3, 0), (4, 1), (4, 2), (2, 3.4), (2, 4.2)]],
    "+": [[(0, 3), (4, 3)], [(2, 1), (2, 5)]],
    "-": [[(0, 3), (4, 3)]],
    "=": [[(0, 2), (4, 2)], [(0, 4), (4, 4)]],
    "/": [[(4, 0), (0, 6)]],
}


class Icon:
    """One 64 x 64 drawing. Shapes are painted in the order they are added (later ones on top)."""

    def __init__(self, name):
        self.name = name
        self.family, self.id = name.split("/")
        self.body = []
        self.defs = []
        self._open = 0

    # ---- the raw elements -------------------------------------------------------------------
    def path(self, d, fill=None, stroke=None, w=W, dash=None, evenodd=False, opacity=None):
        """Any path. `d` comes from the d_* helpers. A shape with holes needs evenodd=True."""
        a = [f'd="{d}"', f'fill="{fill or "none"}"']
        if evenodd:
            a.append('fill-rule="evenodd"')
        a += self._stroke(stroke, w, dash)
        if opacity is not None:
            a.append(f'opacity="{n(opacity)}"')
        self.body.append(f"<path {' '.join(a)}/>")
        return self

    def circle(self, cx, cy, r, fill=None, stroke=None, w=W, dash=None):
        a = [f'cx="{n(cx)}"', f'cy="{n(cy)}"', f'r="{n(r)}"', f'fill="{fill or "none"}"'] + self._stroke(stroke, w, dash)
        self.body.append(f"<circle {' '.join(a)}/>")
        return self

    @staticmethod
    def _stroke(stroke, w, dash):
        if not stroke:
            return []
        a = [f'stroke="{stroke}"', f'stroke-width="{n(w)}"', 'stroke-linecap="round"', 'stroke-linejoin="round"']
        if dash:
            a.append('stroke-dasharray="' + " ".join(n(v) for v in dash) + '"')
        return a

    # ---- shapes -----------------------------------------------------------------------------
    def line(self, *pts, c=LINE, w=W, dash=None, close=False, gap=0):
        """A polyline through the points. `gap` first erases a band that much wider on each side."""
        d = d_poly(pts, close)
        if gap:
            self.path(d, stroke=GAP, w=w + 2 * gap)
        return self.path(d, stroke=c, w=w, dash=dash)

    def poly(self, *pts, fill=P2, stroke=None, w=THIN):
        """A filled polygon."""
        return self.path(d_poly(pts), fill=fill, stroke=stroke, w=w)

    def rect(self, x, y, w, h, r=0, fill=None, stroke=None, sw=W, dash=None):
        """A rectangle from its top-left corner, with corner radius r."""
        return self.path(d_rect(x, y, w, h, r), fill=fill, stroke=stroke, w=sw, dash=dash)

    def ellipse(self, cx, cy, rx, ry, rot=0, fill=None, stroke=None, w=W, dash=None):
        return self.path(d_ellipse(cx, cy, rx, ry, rot), fill=fill, stroke=stroke, w=w, dash=dash)

    def arc(self, cx, cy, r, a0, a1, c=LINE, w=W, ry=None, dash=None, gap=0):
        """A stroked arc from angle a0 to a1 (0 right, 90 up; a1 > a0 is anticlockwise)."""
        d = d_arc(cx, cy, r, a0, a1, ry)
        if gap:
            self.path(d, stroke=GAP, w=w + 2 * gap)
        return self.path(d, stroke=c, w=w, dash=dash)

    def sector(self, cx, cy, r, a0, a1, fill=A1):
        """A filled pie slice."""
        return self.path(f"M {n(cx)} {n(cy)} L {d_arc(cx, cy, r, a0, a1)[2:]} Z", fill=fill)

    def spline(self, *pts, c=A3, w=W, close=False, fill=None, dash=None):
        """A smooth curve through the points."""
        return self.path(d_spline(pts, close), fill=fill, stroke=c, w=w, dash=dash)

    def curve(self, p0, c1, c2, p1, c=A3, w=W, dash=None):
        """One cubic Bezier from p0 to p1 with control points c1, c2."""
        return self.path(f"M {n(p0[0])} {n(p0[1])} C {n(c1[0])} {n(c1[1])} {n(c2[0])} {n(c2[1])} {n(p1[0])} {n(p1[1])}", stroke=c, w=w, dash=dash)

    def dot(self, x, y, r=3.2, c=A3, gap=0):
        """A filled point."""
        if gap:
            self.circle(x, y, r + gap, fill=GAP)
        return self.circle(x, y, r, fill=c)

    def ring(self, x, y, r=3.6, c=A3, w=THIN, gap=0):
        """An open point (a circle outline whose inside is cleared)."""
        self.circle(x, y, r + w / 2 + gap, fill=GAP)
        return self.circle(x, y, r, stroke=c, w=w)

    def head(self, tip, deg, size=9, c=A3):
        """A filled arrowhead whose point is at `tip`, pointing towards angle `deg` (0 right, 90 up)."""
        back = pol(tip[0], tip[1], size, deg + 180)
        left = pol(back[0], back[1], size * 0.55, deg + 90)
        right = pol(back[0], back[1], size * 0.55, deg - 90)
        return self.path(d_poly([tip, left, right]), fill=c, stroke=c, w=1.6)

    def arrow(self, p0, p1, c=A3, w=W, head=9, both=False, gap=0):
        """A straight arrow from p0 to p1, pointing at p1 (and at p0 too with both=True)."""
        deg = math.degrees(math.atan2(-(p1[1] - p0[1]), p1[0] - p0[0]))
        length = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) or 1
        t = head * 0.7 / length
        a = lerp(p0, p1, t) if both else p0
        b = lerp(p1, p0, t)
        if gap:
            self.path(d_poly([p0, p1], False), stroke=GAP, w=w + 2 * gap)
        self.path(d_poly([a, b], False), stroke=c, w=w)
        self.head(p1, deg, head, c)
        if both:
            self.head(p0, deg + 180, head, c)
        return self

    def arc_arrow(self, cx, cy, r, a0, a1, c=A3, w=W, head=9, both=False, ry=None, gap=0):
        """An arrow along an arc from a0 to a1, with its head at a1 (0 right, 90 up)."""
        sign = 1 if a1 > a0 else -1
        trim = math.degrees(head * 0.7 / max(r, 1)) * sign
        s0 = a0 + trim if both else a0
        d = d_arc(cx, cy, r, s0, a1 - trim, ry)
        if gap:
            self.path(d, stroke=GAP, w=w + 2 * gap)
        self.path(d, stroke=c, w=w)

        def tangent(a, s):
            p, q = pol(cx, cy, r, a - s * trim, ry), pol(cx, cy, r, a, ry)
            return math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0]))

        self.head(pol(cx, cy, r, a1, ry), tangent(a1, 1), head, c)
        if both:
            self.head(pol(cx, cy, r, a0, ry), tangent(a0, -1), head, c)
        return self

    def cross(self, x, y, r=5, c=A3, w=W, gap=0):
        """An X mark."""
        self.line((x - r, y - r), (x + r, y + r), c=c, w=w, gap=gap)
        return self.line((x + r, y - r), (x - r, y + r), c=c, w=w, gap=gap)

    def plus(self, x, y, r=5, c=A3, w=W, gap=0):
        self.line((x - r, y), (x + r, y), c=c, w=w, gap=gap)
        return self.line((x, y - r), (x, y + r), c=c, w=w, gap=gap)

    def check(self, x, y, r=6, c=A3, w=W, gap=0):
        """A tick centred near (x, y)."""
        return self.line((x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.7), c=c, w=w, gap=gap)

    def badge(self, x=49, y=49, kind="plus", r=10, c=A3):
        """A round badge (normally bottom right) with a sign cut out of it: plus, minus, cross, check or dot."""
        self.circle(x, y, r + 2.2, fill=GAP)
        self.circle(x, y, r, fill=c)
        k = r * 0.5
        if kind == "plus":
            self.plus(x, y, k, c=GAP, w=3)
        elif kind == "minus":
            self.line((x - k, y), (x + k, y), c=GAP, w=3)
        elif kind == "cross":
            self.cross(x, y, k * 0.8, c=GAP, w=3)
        elif kind == "check":
            self.check(x, y + 0.5, k, c=GAP, w=3)
        elif kind == "dot":
            self.circle(x, y, k * 0.6, fill=GAP)
        return self

    def text(self, s, x, y, size=18, c=LINE, w=THIN, gap=0):
        """Capital letters and digits as strokes. (x, y) is the top-left corner; `size` is the letter height."""
        u = size / 6
        for ch in s.upper():
            for stroke in _GLYPHS.get(ch, []):
                self.line(*[(x + px * u, y + py * u) for px, py in stroke], c=c, w=w, gap=gap)
            x += 5.6 * u
        return self

    # ---- solids in the house style ------------------------------------------------------------
    def box(self, x, y, w, h, d=8, front=P2, top=P1, side=P3, r=0):
        """A block: its front face is the rectangle (x, y, w, h); it goes back by `d` up and to the right."""
        if d:
            self.poly((x, y), (x + d, y - d), (x + w + d, y - d), (x + w, y), fill=top)
            self.poly((x + w, y), (x + w + d, y - d), (x + w + d, y + h - d), (x + w, y + h), fill=side)
        return self.rect(x, y, w, h, r, fill=front)

    def tones(self, active=False):
        """(front, top, side) for `box` and `cyl`: the greys, or the accent tones with active=True."""
        return (A2, A1, A3) if active else (P2, P1, P3)

    def cyl(self, cx, y, rx, h, ry=None, body=P2, top=P1):
        """An upright cylinder: the centre of its top face is (cx, y), it is h tall."""
        ry = rx * 0.36 if ry is None else ry
        self.path(f"M {n(cx - rx)} {n(y)} L {n(cx - rx)} {n(y + h)} A {n(rx)} {n(ry)} 0 0 0 {n(cx + rx)} {n(y + h)} L {n(cx + rx)} {n(y)} Z", fill=body)
        return self.ellipse(cx, y, rx, ry, fill=top)

    def hcyl(self, x, cy, length, ry, rx=None, body=P2, end=P1):
        """A cylinder lying on its side, its left end face centred at (x, cy)."""
        rx = ry * 0.36 if rx is None else rx
        self.path(f"M {n(x)} {n(cy - ry)} L {n(x + length)} {n(cy - ry)} A {n(rx)} {n(ry)} 0 0 1 {n(x + length)} {n(cy + ry)} L {n(x)} {n(cy + ry)} Z", fill=body)
        return self.ellipse(x, cy, rx, ry, fill=end)

    def slab(self, x, y, w, h, skew=10, fill=P2):
        """A flat sheet seen from above at an angle: a parallelogram leaning right by `skew`."""
        return self.poly((x + skew, y), (x + w + skew, y), (x + w, y + h), (x, y + h), fill=fill)

    def plane(self, x, y, w, h, skew=10, fill=A1, edge=A3, sw=THIN):
        """A construction plane: a tinted parallelogram with an outline."""
        return self.path(d_poly([(x + skew, y), (x + w + skew, y), (x + w, y + h), (x, y + h)]), fill=fill, stroke=edge, w=sw)

    def axis(self, p0, p1, c=A3, w=THIN):
        """A construction axis: a long-dash, dot line."""
        return self.path(d_poly([p0, p1], False), stroke=c, w=w, dash=(9, 4.5, 1, 4.5))

    def dashed(self, *pts, c=GUIDE, w=THIN, dash=(4, 4.5), close=False):
        """A dashed reference line (drawn in the guide colour whatever `c` is, unless c is A1/A2/A3)."""
        return self.path(d_poly(pts, close), stroke=c, w=w, dash=dash)

    def sheet(self, x=14, y=8, w=36, h=48, fold=10, fill=P2, corner=P3, r=3):
        """A sheet of paper with a folded top-right corner."""
        self.path(
            f"M {n(x + r)} {n(y)} L {n(x + w - fold)} {n(y)} L {n(x + w)} {n(y + fold)} L {n(x + w)} {n(y + h - r)} A {n(r)} {n(r)} 0 0 1 {n(x + w - r)} {n(y + h)} "
            f"L {n(x + r)} {n(y + h)} A {n(r)} {n(r)} 0 0 1 {n(x)} {n(y + h - r)} L {n(x)} {n(y + r)} A {n(r)} {n(r)} 0 0 1 {n(x + r)} {n(y)} Z",
            fill=fill,
        )
        if fold:
            self.poly((x + w - fold, y), (x + w, y + fold), (x + w - fold, y + fold), fill=corner)
        return self

    def folder(self, x=7, y=14, w=50, h=38, fill=P2, back=P3):
        """A file folder."""
        self.path(d_rect(x, y, w * 0.46, 12, 3), fill=back)
        self.rect(x, y + 5, w, h - 5, 3, fill=back)
        return self.rect(x, y + 11, w, h - 11, 3, fill=fill)

    def gear(self, cx, cy, r, teeth=8, depth=4, hole=None, fill=P2, rot=0):
        """A gear wheel with a round hole."""
        hole = r * 0.36 if hole is None else hole
        d = d_poly(gear_pts(cx, cy, r, teeth, depth, rot))
        if hole:
            d += " " + d_ellipse(cx, cy, hole, hole)
        return self.path(d, fill=fill, evenodd=True)

    # ---- clipping -----------------------------------------------------------------------------
    def clip(self, d):
        """Everything added inside `with ic.clip(d):` is kept only inside the path `d`."""
        ident = f"c{len(self.defs)}"
        self.defs.append(f'<clipPath id="{ident}"><path d="{d}"/></clipPath>')
        return _Clip(self, ident)

    def svg(self):
        if self._open:
            raise ValueError(f"{self.name}: a clip was left open")
        defs = f"<defs>{''.join(self.defs)}</defs>\n" if self.defs else ""
        body = "\n".join(self.body)
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">\n<title>{self.id}</title>\n{defs}{body}\n</svg>\n'


class _Clip:
    def __init__(self, ic, ident):
        self.ic, self.ident = ic, ident

    def __enter__(self):
        self.ic.body.append(f'<g clip-path="url(#{self.ident})">')
        self.ic._open += 1
        return self.ic

    def __exit__(self, *exc):
        self.ic.body.append("</g>")
        self.ic._open -= 1
        return False
