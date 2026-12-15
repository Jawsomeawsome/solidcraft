"""Model icons i to p: joints, inspection, construction planes and points, patterns, plastic features."""
from lib import *  # noqa: F401,F403


def _quad(ic, a, b, c, d, fill=A1, edge=A3, sw=THIN):
    """A construction plane given by its four corners (same look as `ic.plane`)."""
    return ic.path(d_poly([a, b, c, d]), fill=fill, stroke=edge, w=sw)


def _ref(ic, *pts, w=3.4):
    """A reference edge or line: solid guide grey."""
    return ic.line(*pts, c=GUIDE, w=w)


def _refdot(ic, x, y, r=4.6):
    """A reference point: guide grey with a cleared band."""
    return ic.dot(x, y, r, c=GUIDE, gap=1.4)


def _pt(ic, x, y, r=7):
    """The resulting construction point."""
    return ic.dot(x, y, r, c=A3, gap=1.6)


# ---- documents, lists, utilities --------------------------------------------------------------------
@icon("model/import")
def i_import(ic):
    ic.sheet(20, 6, 36, 50)
    ic.arrow((8, 34), (40, 34), gap=1.4, w=5, head=11)


@icon("model/inspect")
def i_inspect(ic):
    ic.box(5, 30, 34, 24, d=9)
    ic.circle(38, 25, 17.5, fill=GAP)
    ic.circle(38, 25, 14, fill=A1, stroke=A3, w=W)
    ic.line((49, 37), (57, 47), c=A3, w=7)


@icon("model/library")
def i_library(ic):
    ic.rect(7, 12, 12, 40, 2, fill=P2)
    ic.rect(21, 6, 12, 46, 2, fill=A2)
    ic.poly((37, 16), (48, 12), (58, 48), (47, 52), fill=P3)
    ic.rect(4, 52, 56, 6, 2, fill=P3)


@icon("model/list")
def i_list(ic):
    for y in (14, 32, 50):
        ic.dot(11, y, 5, c=A3)
        ic.line((25, y), (55, y), c=LINE, w=5)


@icon("model/params")
def i_params(ic):
    for y, x in ((13, 40), (32, 20), (51, 34)):
        ic.line((7, y), (57, y), c=LINE, w=3.4)
        ic.dot(x, y, 6.5, c=A3, gap=1.6)


@icon("model/paste")
def i_paste(ic):
    ic.rect(6, 10, 40, 48, 5, fill=P2)
    ic.rect(16, 4, 20, 13, 3, fill=P3)
    ic.rect(24, 26, 34, 34, 4, fill=GAP, stroke=GAP, sw=4)
    ic.rect(24, 26, 34, 34, 4, fill=A2)


@icon("model/play")
def i_play(ic):
    ic.path(d_poly([(17, 9), (53, 32), (17, 55)]), fill=A2, stroke=A2, w=6)


@icon("model/material")
def i_material(ic):
    ic.box(7, 24, 38, 32, d=11)
    with ic.clip(d_rect(7, 24, 38, 32)):
        for c in range(42, 100, 12):
            x0, x1 = max(7, c - 56), min(45, c - 24)
            ic.line((x0, c - x0), (x1, c - x1), c=A3, w=3.6)


@icon("model/measure")
def i_measure(ic):
    ic.rect(4, 34, 56, 22, 3, fill=P2)
    for i, x in enumerate((12, 22, 32, 42, 52)):
        ic.line((x, 36), (x, 46 if i % 2 == 0 else 41), c=INK, w=2.6)
    ic.line((6, 8), (6, 28), c=LINE, w=THIN)
    ic.line((58, 8), (58, 28), c=LINE, w=THIN)
    ic.arrow((7, 18), (57, 18), both=True, head=8, w=3.6)


# ---- inspection -------------------------------------------------------------------------------------
@icon("model/interference")
def i_interference(ic):
    ic.rect(5, 7, 36, 36, 3, fill=P2)
    ic.rect(23, 21, 36, 36, 3, fill=P3)
    ic.rect(23, 21, 18, 22, 0, fill=A2, stroke=A3, sw=THIN)


@icon("model/iso_analysis")
def i_iso_analysis(ic):
    shape = "M 5 44 C 16 24 30 16 46 8 C 54 22 58 34 59 48 C 42 46 26 50 14 58 Z"
    ic.path(shape, fill=P2)
    with ic.clip(shape):
        ic.curve((16, 28), (30, 36), (34, 46), (30, 58), c=A3, w=3)
        ic.curve((30, 16), (44, 26), (48, 38), (46, 52), c=A3, w=3)
        ic.curve((6, 50), (24, 36), (40, 30), (60, 30), c=A3, w=3)


@icon("model/min_radius")
def i_min_radius(ic):
    ic.path("M 9 7 C 13 63 51 63 55 7", stroke=P3, w=5.5)
    ic.circle(32, 34.6, 11.5, fill=A1, stroke=A3, w=3)
    ic.line((32, 34.6), (40.2, 42.6), c=A3, w=3)
    ic.dot(32, 34.6, 3.2)


@icon("model/overhang_analysis")
def i_overhang_analysis(ic):
    ic.poly((8, 56), (8, 12), (54, 12), (30, 56), fill=P2)
    ic.sector(54, 12, 34, 241.4, 270, fill=A1)
    ic.dashed((54, 12), (54, 58), w=THIN)
    ic.line((54, 12), (30, 56), c=A3, w=5)


@icon("model/print_face")
def i_print_face(ic):
    ic.poly((24, 3), (40, 3), (40, 10), (32, 18), (24, 10), fill=P3)
    ic.poly((14, 24), (38, 24), (50, 36), (50, 46), (14, 46), fill=P2)
    ic.line((14, 47.5), (50, 47.5), c=A3, w=5)
    ic.rect(4, 53, 56, 7, 3, fill=P3)


# ---- bodies and surfaces ----------------------------------------------------------------------------
@icon("model/mesh_body")
def i_mesh_body(ic):
    h = {a: pol(32, 32, 28, a) for a in (90, 150, 210, 270, 330, 30)}
    t = {a: pol(32, 32, 13, a) for a in (90, 210, 330)}
    faces = [
        ((t[90], t[210], t[330]), P2),
        ((t[90], t[210], h[150]), P1),
        ((t[210], t[330], h[270]), P3),
        ((t[330], t[90], h[30]), P2),
        ((t[90], h[90], h[150]), P2),
        ((t[90], h[90], h[30]), P1),
        ((t[210], h[150], h[210]), P2),
        ((t[210], h[210], h[270]), P3),
        ((t[330], h[270], h[330]), P2),
        ((t[330], h[330], h[30]), P3),
    ]
    for pts, tone in faces:
        ic.poly(*pts, fill=tone)
    for pts, _ in faces:
        ic.line(*pts, c=GAP, w=1.8, close=True)


@icon("model/midsurface")
def i_midsurface(ic):
    ic.box(5, 22, 44, 30, d=10)
    ic.line((5, 37), (49, 37), (59, 27), c=A3, w=W, gap=1.2)


@icon("model/normal")
def i_normal(ic):
    ic.slab(4, 36, 44, 22, skew=12, fill=P2)
    ic.arrow((32, 47), (32, 5), gap=1.2, w=5, head=11)
    ic.dot(32, 47, 4, c=A3)


@icon("model/patch")
def i_patch(ic):
    ic.slab(3, 14, 44, 36, skew=14, fill=P2)
    ic.ellipse(32, 32, 15, 10, fill=A2, stroke=A3, w=THIN)


@icon("model/presspull")
def i_presspull(ic):
    ic.box(7, 34, 40, 22, d=10)
    ic.poly((7, 34), (17, 24), (57, 24), (47, 34), fill=A2)
    ic.arrow((32, 4), (32, 46), both=True, gap=1.4, head=9)


@icon("model/pipe")
def i_pipe(ic):
    ic.path("M 15 50 L 15 34 Q 15 16 33 16 L 49 16", stroke=A2, w=17)
    ic.ellipse(15, 52, 8.5, 5, fill=A1)
    ic.ellipse(15, 52, 4.6, 2.6, fill=A3)


@icon("model/perforate")
def i_perforate(ic):
    ic.rect(5, 5, 54, 54, 4, fill=P2)
    for x in (17, 32, 47):
        for y in (17, 32, 47):
            ic.dot(x, y, 4.6, c=A3)


# ---- sheet metal and plastic ------------------------------------------------------------------------
@icon("model/jog")
def i_jog(ic):
    ic.line((7, 48), (26, 48), c=P3, w=8)
    ic.line((26, 48), (38, 18), (57, 18), c=A2, w=8)
    ic.arrow((14, 36), (14, 10), head=8)


@icon("model/path_flange")
def i_path_flange(ic):
    ic.poly((16, 28), (58, 28), (48, 56), (6, 56), fill=P2)
    ic.rect(16, 8, 42, 20, 0, fill=A2)
    ic.poly((16, 8), (16, 28), (6, 56), (6, 36), fill=A3)
    ic.dashed((53, 28), (16, 28), (8, 51), c=A1, w=2.2)


@icon("model/lip")
def i_lip(ic):
    ic.path(d_poly([(6, 24), (16, 24), (16, 46), (48, 46), (48, 24), (58, 24), (58, 56), (6, 56)]), fill=P2)
    ic.rect(6, 10, 5.5, 14, 0, fill=A3)
    ic.rect(52.5, 10, 5.5, 14, 0, fill=A3)


@icon("model/plastic_rule")
def i_plastic_rule(ic):
    ic.sheet(10, 5, 44, 54, fold=12)
    ic.line((21, 28), (21, 47), (43, 47), (43, 28), c=A3, w=5.5)


@icon("model/plastic_assign")
def i_plastic_assign(ic):
    ic.line((8, 34), (8, 54), (44, 54), (44, 34), c=P3, w=8)
    ic.sheet(34, 4, 24, 30, fold=8, fill=A2, corner=A1, r=2)
    ic.arrow((30, 14), (20, 40), head=9)


# ---- joints -----------------------------------------------------------------------------------------
@icon("model/joint")
def i_joint(ic):
    ic.line((11, 52), (32, 22), c=P2, w=13)
    ic.line((53, 52), (32, 22), c=P3, w=13)
    ic.dot(32, 22, 10.5, c=A3, gap=1.6)
    ic.circle(32, 22, 4, fill=GAP)


@icon("model/joint_folder")
def i_joint_folder(ic):
    ic.folder()
    ic.line((18, 46), (32, 32), (46, 46), c=INK, w=5)
    ic.dot(32, 32, 6.5, c=A3, gap=1.4)


@icon("model/joint_origin")
def i_joint_origin(ic):
    ic.box(4, 36, 38, 22, d=10)
    ic.arrow((28, 31), (28, 5), head=8, gap=1.2)
    ic.arrow((28, 31), (59, 31), head=8, gap=1.2)
    ic.arrow((28, 31), (10, 49), head=8, gap=1.2)
    ic.ring(28, 31, 5.5, c=A3, w=3.4, gap=1.2)


@icon("model/origin")
def i_origin(ic):
    ic.arrow((32, 34), (32, 5))
    ic.arrow((32, 34), (59, 34))
    ic.arrow((32, 34), (9, 57))
    ic.dot(32, 34, 6.5, c=A3)


@icon("model/motion_link")
def i_motion_link(ic):
    ic.gear(22, 41, 19, teeth=8, depth=5, fill=P2, rot=10)
    ic.gear(45, 19, 14, teeth=6, depth=5, fill=A2, rot=0)


# ---- patterns ---------------------------------------------------------------------------------------
@icon("model/pattern")
def i_pattern(ic):
    for i, x in enumerate((4, 24, 44)):
        ic.rect(x, 24, 16, 16, 3, fill=P2 if i == 0 else A2)


@icon("model/pattern_center")
def i_pattern_center(ic):
    for i, x in enumerate((4, 24, 44)):
        ic.rect(x, 12, 16, 16, 3, fill=P2 if i == 1 else A2)
    ic.arrow((5, 46), (59, 46), both=True, head=10, w=5)
    ic.line((32, 37), (32, 55), c=A3, w=5)


@icon("model/pattern_flip")
def i_pattern_flip(ic):
    for i, x in enumerate((4, 24, 44)):
        ic.rect(x, 12, 16, 16, 3, fill=P2 if i == 2 else A2)
    ic.arrow((52, 46), (5, 46), head=11, w=5)
    ic.line((52, 37), (52, 55), c=A3, w=5)


@icon("model/pattern_path")
def i_pattern_path(ic):
    pts = [(9, 50), (24, 30), (42, 36), (55, 14)]
    ic.spline(*pts, c=GUIDE, w=2, dash=(3, 4))
    for i, (x, y) in enumerate(pts):
        ic.circle(x, y, 7, fill=P2 if i == 0 else A2)


# ---- construction planes ----------------------------------------------------------------------------
@icon("model/plane_auto")
def i_plane_auto(ic):
    ic.plane(4, 24, 38, 32, skew=13)
    ic.poly(*star(49, 14, 11, 3.6, points=4), fill=A3)


@icon("model/plane_along_path")
def i_plane_along_path(ic):
    ic.spline((4, 52), (18, 42), (32, 33), (46, 30), (60, 18), c=GUIDE, w=3.4)
    _quad(ic, (22, 22), (40, 6), (40, 44), (22, 60))
    ic.spline((32, 33), (46, 30), (60, 18), c=GUIDE, w=3.4)
    ic.dot(32, 33, 4.2, c=A3)


@icon("model/plane_angle")
def i_plane_angle(ic):
    ic.slab(8, 36, 40, 16, skew=10, fill=P2)
    _quad(ic, (48, 52), (58, 36), (24, 10), (14, 26))
    ic.arc_arrow(53, 44, 46, 196, 157, head=8, w=3.4)


@icon("model/plane_axis_point")
def i_plane_axis_point(ic):
    ic.plane(6, 18, 40, 30, skew=12)
    ic.axis((12.5, 58), (32.5, 6), c=GUIDE, w=3)
    _refdot(ic, 44, 33)


@icon("model/plane_midplane")
def i_plane_midplane(ic):
    ic.slab(7, 5, 40, 13, skew=10, fill=P2)
    ic.slab(7, 46, 40, 13, skew=10, fill=P2)
    ic.plane(7, 25.5, 40, 13, skew=10)


@icon("model/plane_perpendicular")
def i_plane_perpendicular(ic):
    ic.slab(3, 36, 46, 22, skew=12, fill=P2)
    ic.rect(17, 5, 32, 42, 0, fill=A1, stroke=A3, sw=THIN)
    ic.line((17, 39), (25, 39), (25, 47), c=A3, w=2.2)


@icon("model/plane_square_to_line")
def i_plane_square_to_line(ic):
    _ref(ic, (32, 34), (32, 60))
    ic.plane(6, 24, 40, 20, skew=12)
    ic.line((32, 4), (32, 34), c=GUIDE, w=3.4, gap=1.2)
    _refdot(ic, 32, 34)


@icon("model/plane_tangent")
def i_plane_tangent(ic):
    ic.cyl(21, 18, 16, 34)
    _quad(ic, (37, 58), (37, 22), (57, 6), (57, 42))


@icon("model/plane_three_points")
def i_plane_three_points(ic):
    ic.plane(5, 16, 40, 32, skew=14)
    _refdot(ic, 24, 23)
    _refdot(ic, 49, 26)
    _refdot(ic, 18, 42)


@icon("model/plane_two_edges")
def i_plane_two_edges(ic):
    ic.plane(8, 18, 36, 28, skew=12)
    _ref(ic, (4.6, 54), (23.4, 10), w=4)
    _ref(ic, (40.6, 54), (59.4, 10), w=4)


# ---- construction points ----------------------------------------------------------------------------
@icon("model/point_along_path")
def i_point_along_path(ic):
    ic.spline((6, 52), (20, 30), (40, 36), (58, 12), c=GUIDE, w=3.4)
    ic.ring(6, 52, 3, c=GUIDE, w=2.4)
    _pt(ic, 40, 36)


@icon("model/point_center")
def i_point_center(ic):
    ic.circle(32, 32, 24, stroke=GUIDE, w=3.4)
    _pt(ic, 32, 32)


@icon("model/point_edge_plane")
def i_point_edge_plane(ic):
    _ref(ic, (32, 34), (24, 60))
    ic.slab(4, 22, 44, 24, skew=12, fill=P2)
    ic.line((41, 5), (32, 34), c=GUIDE, w=3.4, gap=1.2)
    _pt(ic, 32, 34)


@icon("model/point_three_planes")
def i_point_three_planes(ic):
    ic.rect(20, 5, 38, 31, 0, fill=P2)
    ic.poly((20, 36), (58, 36), (44, 59), (6, 59), fill=P3)
    ic.poly((20, 5), (20, 36), (6, 59), (6, 28), fill=P1)
    _pt(ic, 20, 36)


@icon("model/point_two_edges")
def i_point_two_edges(ic):
    _ref(ic, (6, 50), (58, 18), w=4)
    _ref(ic, (12, 10), (50, 58), w=4)
    _pt(ic, 32.3, 35.6)


@icon("model/point_vertex")
def i_point_vertex(ic):
    ic.box(6, 28, 36, 28, d=11)
    _pt(ic, 42, 28)
