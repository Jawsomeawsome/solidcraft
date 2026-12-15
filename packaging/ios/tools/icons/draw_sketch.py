"""2D sketch tools, sketch constraints, construction lines and assembly constraints.

Vocabulary: the curve a tool creates is an accent stroke, the points that define it are open rings
(picked points) or dots (centres), and whatever it refers to is in the neutral line colour or the
guide grey. Constraint icons draw the constrained geometry itself in a heavier accent stroke.
"""
from lib import *  # noqa: F401,F403

PT = dict(r=4.4, c=A3, w=3)  # a picked point, as in model/line
CW = 5  # the stroke of constraint icons, as in model/c_parallel
CDASH = (7, 6.5)  # construction lines


def d_slot(p0, p1, hw):
    """The outline of a straight slot: two arc centres and a half width."""
    th = math.degrees(math.atan2(-(p1[1] - p0[1]), p1[0] - p0[0]))
    a = pol(p0[0], p0[1], hw, th + 90)
    return f"M {n(a[0])} {n(a[1])} L {d_arc(p1[0], p1[1], hw, th + 90, th - 90)[2:]} L {d_arc(p0[0], p0[1], hw, th - 90, th - 270)[2:]} Z"


def d_arc_slot(cx, cy, r, hw, a0, a1):
    """The outline of a curved slot whose centre line is the arc a0..a1 of radius r."""
    e0, e1 = pol(cx, cy, r, a0), pol(cx, cy, r, a1)
    return " ".join(
        [
            d_arc(cx, cy, r + hw, a0, a1),
            d_arc(e1[0], e1[1], hw, a1, a1 + 180, move=False),
            d_arc(cx, cy, r - hw, a1, a0, move=False),
            d_arc(e0[0], e0[1], hw, a0 + 180, a0 + 360, move=False),
            "Z",
        ]
    )


def d_cubic(p0, c1, c2, p1):
    return f"M {n(p0[0])} {n(p0[1])} C {n(c1[0])} {n(c1[1])} {n(c2[0])} {n(c2[1])} {n(p1[0])} {n(p1[1])}"


def cubic_at(p0, c1, c2, p1, t):
    """A point on a cubic Bezier and its unit tangent."""
    u = 1 - t
    x = u**3 * p0[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t**3 * p1[0]
    y = u**3 * p0[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t**3 * p1[1]
    dx = 3 * u * u * (c1[0] - p0[0]) + 6 * u * t * (c2[0] - c1[0]) + 3 * t * t * (p1[0] - c2[0])
    dy = 3 * u * u * (c1[1] - p0[1]) + 6 * u * t * (c2[1] - c1[1]) + 3 * t * t * (p1[1] - c2[1])
    m = math.hypot(dx, dy) or 1
    return (x, y), (dx / m, dy / m)


def cline(ic, p0, p1):
    """A construction line: a dashed accent stroke."""
    ic.path(d_poly([p0, p1], False), stroke=A3, w=W, dash=CDASH)


def node(ic, x, y, s=7, c=A3):
    """A square control point."""
    ic.rect(x - s / 2 - 1.4, y - s / 2 - 1.4, s + 2.8, s + 2.8, fill=GAP)
    ic.rect(x - s / 2, y - s / 2, s, s, fill=c)


# ---- lines ------------------------------------------------------------------------------------------
@icon("model/line_mid")
def i_line_mid(ic):
    ic.line((12, 50), (52, 14), c=A3)
    ic.dot(32, 32, 5.6, gap=2)
    ic.ring(52, 14, **PT)


@icon("model/centerline")
def i_centerline(ic):
    ic.path(d_poly([(12, 50), (52, 14)], False), stroke=A3, w=W, dash=(11, 6, 1, 6))
    ic.ring(12, 50, **PT)
    ic.ring(52, 14, **PT)


@icon("model/infinite")
def i_infinite(ic):
    ic.arrow((6, 54), (58, 10), both=True)
    ic.ring(32, 32, **PT, gap=1.2)


@icon("model/construction")
def i_construction(ic):
    ic.line((9, 14), (55, 14), c=A3, w=CW)
    ic.path(d_poly([(9, 50), (55, 50)], False), stroke=A3, w=CW, dash=(7, 7.5))
    ic.arrow((23, 40), (23, 23), c=LINE, w=3.4, head=8)
    ic.arrow((41, 24), (41, 41), c=LINE, w=3.4, head=8)


@icon("model/drawing_centre_line")
def i_drawing_centre_line(ic):
    ic.line((13, 13), (13, 51))
    ic.line((51, 13), (51, 51))
    ic.axis((32, 4), (32, 60), w=3.6)


# ---- construction lines -------------------------------------------------------------------------------
@icon("model/construction_line")
def i_construction_line(ic):
    cline(ic, (5, 54), (59, 10))
    ic.ring(20, 41.8, **PT)
    ic.ring(44, 22.2, **PT)


@icon("model/construction_line_horizontal")
def i_construction_line_horizontal(ic):
    ic.line((16, 50), (48, 50), c=GUIDE, w=THIN)
    cline(ic, (4, 28), (60, 28))
    ic.ring(32, 28, **PT)


@icon("model/construction_line_vertical")
def i_construction_line_vertical(ic):
    ic.line((14, 16), (14, 48), c=GUIDE, w=THIN)
    cline(ic, (36, 4), (36, 60))
    ic.ring(36, 32, **PT)


@icon("model/construction_line_angle")
def i_construction_line_angle(ic):
    ic.sector(10, 52, 24, 0, 40, fill=A1)
    ic.line((10, 52), (58, 52))
    cline(ic, (10, 52), (56, 13.4))
    ic.ring(10, 52, **PT)


@icon("model/construction_line_bisector")
def i_construction_line_bisector(ic):
    ic.line((58, 54), (8, 54), (25.1, 7))
    cline(ic, (8, 54), (56, 20.4))


@icon("model/construction_line_parallel")
def i_construction_line_parallel(ic):
    ic.line((8, 42), (36, 10))
    cline(ic, (21, 59), (58, 16.7))
    ic.ring(39.5, 37.9, **PT)


@icon("model/construction_line_perpendicular")
def i_construction_line_perpendicular(ic):
    ic.line((6, 48), (58, 48))
    ic.line((32, 38), (42, 38), (42, 48), c=GUIDE, w=THIN)
    cline(ic, (32, 4), (32, 60))
    ic.ring(32, 18, **PT)


@icon("model/construction_line_tangent_at")
def i_construction_line_tangent_at(ic):
    ic.circle(24, 40, 16, stroke=LINE)
    cline(ic, (10.6, 4), (60, 53.4))
    ic.ring(35.3, 28.7, **PT)


@icon("model/construction_line_tangent_external")
def i_construction_line_tangent_external(ic):
    ic.circle(20, 44, 13, stroke=LINE)
    cline(ic, (54, 10), (3.4, 38.4))
    ic.ring(54, 10, **PT)


@icon("model/construction_line_tangent_two")
def i_construction_line_tangent_two(ic):
    ic.circle(22, 36, 16, stroke=LINE)
    ic.circle(49, 29, 9, stroke=LINE)
    cline(ic, (4, 17.9), (60, 17.9))


# ---- arcs and circles -----------------------------------------------------------------------------------
@icon("model/arc3")
def i_arc3(ic):
    ic.arc(32, 46, 24, 0, 180, c=A3)
    ic.ring(8, 46, **PT)
    ic.ring(56, 46, **PT)
    ic.ring(32, 22, **PT)


@icon("model/arc_center")
def i_arc_center(ic):
    ic.line((52, 52), (12, 52), (12, 12), c=GUIDE, w=2)
    ic.arc(12, 52, 40, 0, 90, c=A3)
    ic.dot(12, 52, 3.8)
    ic.ring(52, 52, **PT)
    ic.ring(12, 12, **PT)


@icon("model/arc_tangent")
def i_arc_tangent(ic):
    ic.line((6, 52), (28, 52))
    ic.arc(28, 26, 26, 270, 400, c=A3)
    ic.ring(28, 52, **PT)
    ic.ring(47.9, 9.3, **PT)


@icon("model/circle2")
def i_circle2(ic):
    ic.circle(32, 32, 23, stroke=A3)
    ic.line((15.7, 48.3), (48.3, 15.7), c=GUIDE, w=2)
    ic.ring(15.7, 48.3, **PT)
    ic.ring(48.3, 15.7, **PT)


@icon("model/circle3")
def i_circle3(ic):
    ic.circle(32, 32, 23, stroke=A3)
    for a in (90, 210, 330):
        x, y = pol(32, 32, 23, a)
        ic.ring(x, y, **PT)


@icon("model/circle_tt")
def i_circle_tt(ic):
    ic.line((7, 6), (7, 57), (58, 57))
    ic.circle(32, 32, 20.8, stroke=A3)
    ic.dot(9.1, 32, 3.4, gap=1.2)
    ic.dot(32, 54.9, 3.4, gap=1.2)


@icon("model/circle_ttt")
def i_circle_ttt(ic):
    ic.line((32, 4), (5, 56), (59, 56), close=True, w=3.4)
    ic.circle(32, 39.6, 14.2, stroke=A3)


@icon("model/ellipse")
def i_ellipse(ic):
    ic.ellipse(32, 32, 24, 16, stroke=A3)
    ic.line((32, 16), (32, 32), (56, 32), c=GUIDE, w=2)
    ic.dot(32, 32, 3.4)
    ic.ring(56, 32, **PT)
    ic.ring(32, 16, **PT)


@icon("model/conic")
def i_conic(ic):
    ic.dashed((8, 54), (32, 6), (56, 54))
    ic.path("M 8 54 Q 32 6 56 54", stroke=A3)
    ic.ring(8, 54, **PT)
    ic.ring(56, 54, **PT)
    ic.dot(32, 6, 3.6, c=GUIDE)


# ---- rectangles, polygons, slots ----------------------------------------------------------------------
@icon("model/rect3")
def i_rect3(ic):
    pts = [(11, 38), (43, 50), (52, 26), (20, 14)]
    ic.line(*pts, c=A3, close=True)
    for x, y in pts[:3]:
        ic.ring(x, y, **PT)


@icon("model/rect_center")
def i_rect_center(ic):
    ic.rect(8, 15, 48, 34, stroke=A3)
    ic.line((32, 32), (56, 15), c=GUIDE, w=2)
    ic.dot(32, 32, 3.8)
    ic.ring(56, 15, **PT)


@icon("model/rect_edge_center")
def i_rect_edge_center(ic):
    ic.rect(8, 15, 48, 34, stroke=A3)
    ic.dot(32, 49, 5.6, gap=2)
    ic.ring(56, 15, **PT)


@icon("model/rect_rounded")
def i_rect_rounded(ic):
    ic.rect(8, 13, 48, 38, 14, stroke=A3)
    ic.line((22, 27), (12.1, 17.1), c=GUIDE, w=2)
    ic.dot(22, 27, 3.4)


@icon("model/polygon")
def i_polygon(ic):
    ic.circle(32, 32, 24, stroke=GUIDE, w=2, dash=(3, 4))
    ic.line(*regular(32, 32, 24, 6), c=A3, close=True)
    ic.dot(32, 32, 3.4)
    ic.ring(*pol(32, 32, 24, 30), **PT)


@icon("model/polygon_circumscribed")
def i_polygon_circumscribed(ic):
    ic.line(*regular(32, 32, 26, 6), c=A3, close=True)
    ic.circle(32, 32, 17.5, stroke=GUIDE, w=2, dash=(3, 4))
    ic.dot(32, 32, 3.4)
    ic.ring(54.5, 32, **PT)


@icon("model/polygon_edge")
def i_polygon_edge(ic):
    pts = regular(32, 32, 25, 6, rot=0)
    ic.line(*pts, c=A3, close=True)
    ic.ring(*pts[4], **PT)
    ic.ring(*pts[5], **PT)


@icon("model/slot")
def i_slot(ic):
    ic.path(d_slot((21, 32), (43, 32), 12), stroke=A3)
    ic.line((21, 32), (43, 32), c=GUIDE, w=2)
    ic.dot(21, 32, 3.8)
    ic.dot(43, 32, 3.8)


@icon("model/slot_center")
def i_slot_center(ic):
    ic.path(d_slot((21, 32), (43, 32), 12), stroke=A3)
    ic.line((32, 32), (43, 32), c=GUIDE, w=2)
    ic.dot(32, 32, 3.8)
    ic.ring(43, 32, r=3.6, c=A3, w=2.6)


@icon("model/slot_overall")
def i_slot_overall(ic):
    ic.path(d_slot((21, 32), (43, 32), 12), stroke=A3)
    ic.line((9, 32), (55, 32), c=GUIDE, w=2)
    ic.ring(9, 32, **PT)
    ic.ring(55, 32, **PT)


@icon("model/arc_slot")
def i_arc_slot(ic):
    ic.path(d_arc_slot(32, 53, 26, 8, 40, 140), stroke=A3)
    for a in (40, 90, 140):
        ic.dot(*pol(32, 53, 26, a), 3.4)


@icon("model/arc_slot_center")
def i_arc_slot_center(ic):
    e0, e1 = pol(32, 53, 26, 40), pol(32, 53, 26, 140)
    ic.line(e0, (32, 53), e1, c=GUIDE, w=2)
    ic.path(d_arc_slot(32, 53, 26, 8, 40, 140), stroke=A3)
    ic.dot(32, 53, 3.8)
    ic.dot(*e0, 3.4)
    ic.dot(*e1, 3.4)


# ---- free curves ------------------------------------------------------------------------------------------
@icon("model/spline")
def i_spline(ic):
    pts = [(8, 44), (23, 18), (41, 46), (56, 20)]
    ic.spline(*pts)
    for x, y in pts:
        ic.ring(x, y, **PT)


@icon("model/spline_cv")
def i_spline_cv(ic):
    pts = [(8, 50), (20, 8), (44, 56), (56, 14)]
    ic.dashed(*pts)
    ic.curve(*pts)
    for x, y in pts:
        node(ic, x, y)


@icon("model/blend")
def i_blend(ic):
    ic.line((5, 52), (20, 46))
    ic.line((44, 14), (59, 20))
    ic.curve((20, 46), (36, 39.6), (28, 7.6), (44, 14))
    ic.ring(20, 46, **PT)
    ic.ring(44, 14, **PT)


@icon("model/equation_curve")
def i_equation_curve(ic):
    ic.line((8, 6), (8, 58), w=THIN)
    ic.line((8, 33), (60, 33), w=THIN)
    d = d_spline([(10, 33), (21, 13), (33, 33), (45, 53), (56, 33)], tension=0.8)
    ic.path(d, stroke=GAP, w=W + 2.4)
    ic.path(d, stroke=A3)


@icon("model/airfoil")
def i_airfoil(ic):
    ic.path("M 6 36 C 9 16 36 16 58 38 C 40 40 14 48 6 36 Z", fill=A1, stroke=A3)


@icon("model/fit_section")
def i_fit_section(ic):
    ic.spline((7, 50), (20, 34), (36, 22), (57, 18))
    for x, y in ((9, 38), (17, 47), (24, 23), (33, 33), (41, 13), (50, 27)):
        ic.dot(x, y, 3.6, c=LINE, gap=1.2)


@icon("model/iso_curve")
def i_iso_curve(ic):
    ic.path("M 6 22 Q 32 4 58 22 L 58 54 Q 32 36 6 54 Z", fill=P2)
    ic.path("M 6 38 Q 32 20 58 38", stroke=A3)


@icon("model/svg")
def i_svg(ic):
    ic.sheet(12, 5, 40, 54)
    ic.curve((21, 46), (21, 26), (43, 46), (43, 27), w=3.6)
    node(ic, 21, 46)
    node(ic, 43, 27)


# ---- modify -----------------------------------------------------------------------------------------------
@icon("model/sketch_fillet")
def i_sketch_fillet(ic):
    ic.dashed((8, 25), (8, 8), (25, 8))
    ic.line((8, 56), (8, 30))
    ic.line((30, 8), (56, 8))
    ic.arc(30, 30, 22, 90, 180, c=A3)


@icon("model/sketch_chamfer")
def i_sketch_chamfer(ic):
    ic.dashed((8, 25), (8, 8), (25, 8))
    ic.line((8, 56), (8, 30))
    ic.line((30, 8), (56, 8))
    ic.line((8, 30), (30, 8), c=A3)


@icon("model/sketch_chamfer_two_distances")
def i_sketch_chamfer_two_distances(ic):
    ic.dashed((8, 39), (8, 8), (15, 8))
    ic.line((8, 56), (8, 44))
    ic.line((20, 8), (56, 8))
    ic.line((8, 44), (20, 8), c=A3)
    ic.ring(8, 44, **PT)
    ic.ring(20, 8, **PT)


@icon("model/sketch_chamfer_angle")
def i_sketch_chamfer_angle(ic):
    ic.sector(36, 8, 20, 180, 227, fill=A1)
    ic.dashed((8, 33), (8, 8), (31, 8))
    ic.line((8, 56), (8, 38))
    ic.line((36, 8), (56, 8))
    ic.line((8, 38), (36, 8), c=A3)
    ic.arc(36, 8, 20, 180, 227, c=A3, w=THIN)


@icon("model/trim")
def i_trim(ic):
    ic.line((30, 6), (30, 58))
    ic.line((5, 32), (30, 32), c=A3)
    ic.dashed((36, 32), (60, 32))
    ic.cross(48, 32, 7, gap=1.4)


@icon("model/extend")
def i_extend(ic):
    ic.line((55, 6), (55, 58))
    ic.line((5, 32), (24, 32))
    ic.arrow((29, 32), (52, 32))


@icon("model/merge_lines")
def i_merge_lines(ic):
    ic.line((8, 13), (56, 13), w=3.4)
    for x in (8, 32, 56):
        ic.dot(x, 13, 4.6, c=LINE, gap=1.4)
    ic.arrow((32, 23), (32, 40), w=3.4, head=8)
    ic.line((8, 51), (56, 51), c=A3)
    ic.ring(8, 51, **PT)
    ic.ring(56, 51, **PT)


@icon("model/offset")
def i_offset(ic):
    ic.arc(56, 56, 48, 90, 180)
    ic.arc(56, 56, 24, 90, 180, c=A3)
    a, b = pol(56, 56, 44, 135), pol(56, 56, 28, 135)
    ic.arrow(a, b, w=3.4, head=8)


@icon("model/offset_two_sides")
def i_offset_two_sides(ic):
    ic.arc(56, 56, 48, 90, 180, c=A3)
    ic.arc(56, 56, 36, 90, 180)
    ic.arc(56, 56, 16, 90, 180, c=A3)


@icon("model/offset_symmetric")
def i_offset_symmetric(ic):
    ic.arc(56, 56, 48, 90, 180, c=A3)
    ic.arc(56, 56, 34, 90, 180, c=GUIDE, w=THIN, dash=(5, 5))
    ic.arc(56, 56, 20, 90, 180, c=A3)
    ic.arrow(pol(56, 56, 22, 135), pol(56, 56, 46, 135), w=3, head=7, both=True)


@icon("model/sketch_mirror")
def i_sketch_mirror(ic):
    ic.axis((32, 4), (32, 60), c=GUIDE)
    ic.line((24, 14), (24, 50), (7, 50), close=True)
    ic.line((40, 14), (40, 50), (57, 50), c=A3, close=True)


# ---- sketches and references --------------------------------------------------------------------------
def pencil(ic, tip, deg, length=30, hw=5):
    def at(u, v):
        p = pol(tip[0], tip[1], u, deg)
        return pol(p[0], p[1], v, deg + 90)

    ic.poly(at(-2, 0), at(9, hw + 2), at(length + 2, hw + 2), at(length + 2, -hw - 2), at(9, -hw - 2), fill=GAP)
    ic.poly(at(0, 0), at(9, hw), at(9, -hw), fill=A3)
    ic.poly(at(9, hw), at(length, hw), at(length, -hw), at(9, -hw), fill=A2)


@icon("model/sketch")
def i_sketch(ic):
    ic.slab(4, 28, 42, 28, skew=14)
    ic.line((14, 50), (22, 34), (44, 34), (36, 50), c=A3, w=3.6, close=True)
    pencil(ic, (34, 36), 52, length=30)


@icon("model/sketch3d")
def i_sketch3d(ic):
    ic.poly((4, 58), (38, 58), (58, 38), (24, 38), fill=P2)
    pts = [(13, 52), (35, 52), (47, 40), (47, 9)]
    ic.line(*pts, c=A3)
    for x, y in pts:
        ic.dot(x, y, 4.6, gap=1.4)


@icon("model/finish")
def i_finish(ic):
    ic.circle(32, 32, 26, fill=A2)
    ic.check(32, 33, 13, c=GAP, w=6.5)


@icon("model/project")
def i_project(ic):
    ic.slab(4, 40, 42, 18, skew=16, fill=A1)
    ic.line((18, 53), (36, 53), (43, 45), (25, 45), c=A3, w=3.4, close=True)
    ic.box(20, 9, 18, 13, d=6)
    ic.arrow((32, 26), (32, 41), w=3.4, head=8)


@icon("model/project_surface")
def i_project_surface(ic):
    ic.path("M 6 40 Q 32 22 58 40 L 58 59 Q 32 41 6 59 Z", fill=P2)
    ic.path("M 12 46 Q 32 33 52 46", stroke=A3)
    ic.line((12, 7), (52, 7))
    ic.arrow((32, 13), (32, 30), w=3.4, head=8)


@icon("model/include")
def i_include(ic):
    ic.box(9, 26, 34, 30, d=11)
    ic.line((9, 26), (43, 26), (54, 15), c=A3)
    for x, y in ((9, 26), (43, 26), (54, 15)):
        ic.dot(x, y, 4.6, gap=1.4)


@icon("model/intersect")
def i_intersect(ic):
    ic.box(19, 12, 22, 46, d=8)
    ic.poly((3, 41), (43, 41), (61, 23), (21, 23), fill=A1)
    ic.box(19, 12, 22, 24, d=8)
    ic.line((19, 36), (41, 36), (49, 28), c=A3, w=3.6)


@icon("model/intersection_curve")
def i_intersection_curve(ic):
    ic.rect(14, 38, 36, 21, fill=P3)
    ic.slab(4, 28, 42, 20, skew=14)
    ic.rect(14, 6, 36, 32, fill=P3)
    ic.line((14, 38), (50, 38), c=A3)


@icon("model/spun")
def i_spun(ic):
    ic.path("M 20 22 L 44 22 L 52 38 L 44 58 L 20 58 L 12 38 Z", fill=P2)
    ic.line((32, 22), (44, 22), (52, 38), (44, 58), (32, 58), c=A3)
    ic.line((32, 26), (32, 54), c=INK, w=2, dash=(5, 4))
    ic.arc_arrow(32, 11, 17, -30, 215, ry=6, c=LINE, w=3.4, head=8)


@icon("model/snap")
def i_snap(ic):
    ic.line((7, 57), (32, 32))
    ic.rect(20, 20, 24, 24, fill=GAP)
    ic.rect(21, 21, 22, 22, stroke=A3, sw=3.6)
    ic.dot(32, 32, 4)
    ic.arrow((59, 5), (47, 17), w=3.6, head=9)


@icon("model/offset_face")
def i_offset_face(ic):
    ic.box(4, 28, 26, 26, d=8)
    ic.box(30, 28, 9, 26, d=8, front=A2, top=A1, side=A3)
    ic.arrow((45, 38), (61, 38), head=8)


@icon("model/offset_surface")
def i_offset_surface(ic):
    def band(y):
        return f"M 6 {n(y + 8)} Q 32 {n(y - 6)} 58 {n(y + 8)} L 58 {n(y + 19)} Q 32 {n(y + 5)} 6 {n(y + 19)} Z"

    ic.path(band(39), fill=P2)
    ic.path(band(8), fill=A2)
    ic.arrow((32, 40), (32, 23), w=3.4, head=8)


# ---- sketch constraints ---------------------------------------------------------------------------------
@icon("model/c_coincident")
def i_c_coincident(ic):
    ic.line((8, 54), (32, 22), (56, 54), c=A3, w=CW)
    ic.ring(32, 22, r=8.5, c=A3, w=3.4, gap=1.2)
    ic.dot(32, 22, 3.6)


@icon("model/c_collinear")
def i_c_collinear(ic):
    ic.dashed((24, 38), (40, 26))
    ic.line((6, 51.5), (22, 39.5), c=A3, w=CW)
    ic.line((42, 24.5), (58, 12.5), c=A3, w=CW)


@icon("model/c_concentric")
def i_c_concentric(ic):
    ic.circle(32, 32, 24, stroke=A3, w=CW)
    ic.circle(32, 32, 12, stroke=A3, w=W)
    ic.dot(32, 32, 3.2)


@icon("model/c_equal")
def i_c_equal(ic):
    ic.line((11, 23), (53, 23), c=A3, w=7)
    ic.line((11, 41), (53, 41), c=A3, w=7)


@icon("model/c_fix")
def i_c_fix(ic):
    ic.path("M 21 30 L 21 20 A 11 11 0 0 1 43 20 L 43 30", stroke=A3, w=5.5)
    ic.rect(12, 28, 40, 29, 5, fill=A2)
    ic.circle(32, 40, 4.4, fill=GAP)
    ic.line((32, 41), (32, 48), c=GAP, w=3.4)


@icon("model/c_group")
def i_c_group(ic):
    ic.rect(6, 8, 52, 48, 7, stroke=GUIDE, sw=THIN, dash=(5, 5))
    ic.circle(25, 26, 9, stroke=A3)
    ic.rect(31, 31, 17, 15, stroke=A3)


@icon("model/c_horizontal")
def i_c_horizontal(ic):
    ic.line((11, 32), (53, 32), c=A3, w=CW)
    ic.dot(11, 32, 6)
    ic.dot(53, 32, 6)


@icon("model/c_vertical")
def i_c_vertical(ic):
    ic.line((32, 11), (32, 53), c=A3, w=CW)
    ic.dot(32, 11, 6)
    ic.dot(32, 53, 6)


@icon("model/c_hv")
def i_c_hv(ic):
    ic.line((13, 11), (13, 51), (53, 51), c=A3, w=CW)
    for x, y in ((13, 11), (13, 51), (53, 51)):
        ic.dot(x, y, 6)


@icon("model/c_midpoint")
def i_c_midpoint(ic):
    ic.line((9, 49), (55, 15), c=A3, w=CW)
    ic.line((4.8, 43.4), (13.2, 54.6), c=A3, w=3.4)
    ic.line((50.8, 9.4), (59.2, 20.6), c=A3, w=3.4)
    ic.ring(32, 32, r=7, c=A3, w=3.4, gap=1.2)


@icon("model/c_perpendicular")
def i_c_perpendicular(ic):
    ic.line((8, 50), (56, 50), c=A3, w=CW)
    ic.line((32, 50), (32, 10), c=A3, w=CW)


@icon("model/c_pierce")
def i_c_pierce(ic):
    ic.line((32, 36), (25, 60))
    ic.plane(4, 25, 42, 22, skew=14, edge=None)
    ic.curve((47, 4), (41, 14), (35, 26), (32, 36), c=LINE)
    ic.dot(32, 36, 5.6, gap=1.6)


@icon("model/c_polygon")
def i_c_polygon(ic):
    ic.line(*regular(32, 34, 26, 5), c=A3, w=CW, close=True)
    ic.dot(32, 34, 4)


@icon("model/c_smooth")
def i_c_smooth(ic):
    b = ((6, 58), (20, 24), (44, 24), (58, 58))
    for t, k in ((0.2, 11), (0.35, 15), (0.5, 17), (0.65, 15), (0.8, 11)):
        (x, y), (tx, ty) = cubic_at(*b, t)
        ic.line((x, y), (x + ty * k, y - tx * k), c=GUIDE, w=2.6)
    ic.curve(*b, w=CW)
    ic.ring(32, 32.5, r=5.2, c=A3, w=3)


@icon("model/c_symmetry")
def i_c_symmetry(ic):
    ic.axis((32, 4), (32, 60), c=GUIDE)
    ic.line((22, 12), (9, 52), c=A3, w=CW)
    ic.line((42, 12), (55, 52), c=A3, w=CW)


@icon("model/c_tangent")
def i_c_tangent(ic):
    ic.circle(25, 39, 17, stroke=A3, w=CW)
    ic.line((16, 6), (58, 48), c=A3, w=CW)


@icon("model/auto_constrain")
def i_auto_constrain(ic):
    ic.line((10, 10), (10, 54), (54, 54))
    ic.line((10, 41), (23, 41), (23, 54), c=A3, w=3.4)
    ic.poly(*star(41, 23, 16, 5, points=4), fill=A3)


@icon("model/constrainer")
def i_constrainer(ic):
    ic.line((8, 56), (8, 16), (48, 56), close=True)
    ic.circle(44, 21, 17.5, fill=GAP)
    ic.circle(44, 21, 15, fill=A3)
    ic.line((36, 28), (52, 28), c=GAP, w=3.4)
    ic.line((44, 28), (44, 13), c=GAP, w=3.4)


# ---- assembly constraints ---------------------------------------------------------------------------------
@icon("model/constraint_mate")
def i_constraint_mate(ic):
    ic.rect(5, 12, 26, 40, 3, fill=P2)
    ic.rect(33, 12, 26, 40, 3, fill=A2)
    ic.arrow((9, 32), (27, 32), c=GAP, w=3.4, head=8)
    ic.arrow((55, 32), (37, 32), c=GAP, w=3.4, head=8)


@icon("model/constraint_flush")
def i_constraint_flush(ic):
    ic.rect(13, 7, 30, 23, 3, fill=P2)
    ic.rect(13, 34, 44, 23, 3, fill=A2)
    ic.line((7, 4), (7, 60), c=A3, w=3.6)
    ic.arrow((38, 18.5), (18, 18.5), c=GAP, w=3.4, head=8)
    ic.arrow((38, 45.5), (18, 45.5), c=GAP, w=3.4, head=8)


@icon("model/constraint_distance")
def i_constraint_distance(ic):
    ic.rect(4, 11, 12, 42, 3, fill=P2)
    ic.rect(48, 11, 12, 42, 3, fill=A2)
    ic.arrow((19, 32), (45, 32), both=True, w=3.4, head=8)


@icon("model/constraint_angle")
def i_constraint_angle(ic):
    ic.rect(6, 46, 52, 11, 2, fill=P2)
    h, a = (10, 45), 40
    e = pol(h[0], h[1], 50, a)
    ic.poly(h, e, pol(e[0], e[1], 11, a + 90), pol(h[0], h[1], 11, a + 90), fill=A2)
    ic.arc_arrow(10, 45, 40, 3, 37, both=True, w=3.4, head=7)


@icon("model/constraint_concentric")
def i_constraint_concentric(ic):
    ic.path(d_ellipse(32, 32, 26, 26) + " " + d_ellipse(32, 32, 15, 15), fill=P2, evenodd=True)
    ic.circle(32, 32, 10.5, fill=A2)


@icon("model/constraint_insert")
def i_constraint_insert(ic):
    ic.path(d_rect(7, 36, 46, 22, 2) + " " + d_rect(21, 34, 18, 15), fill=P2, evenodd=True)
    ic.rect(23.5, 12, 13, 31, fill=A2)
    ic.rect(14, 5, 32, 9, 2, fill=A3)
    ic.arrow((54, 7), (54, 29), w=3.6, head=8)


@icon("model/constraint_point_on_axis")
def i_constraint_point_on_axis(ic):
    ic.hcyl(9, 32, 26, 15)
    ic.axis((3, 32), (61, 32), c=A3)
    ic.circle(50, 32, 9.4, fill=GAP)
    ic.circle(50, 32, 7.4, fill=A2)


@icon("model/constraint_tangent")
def i_constraint_tangent(ic):
    ic.rect(5, 45, 54, 12, 2, fill=P2)
    ic.circle(32, 25, 19, fill=A2)
    ic.dot(32, 44.5, 4, gap=1.4)
