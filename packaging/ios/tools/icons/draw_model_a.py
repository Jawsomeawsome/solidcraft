"""Model icons a to h: construction axes, solid and surface features, sheet metal, frames, analysis, contact, utilities."""
from lib import *  # noqa: F401,F403


def _sparkle(ic, x, y, r, c=A3):
    """A four-pointed spark: "automatic" or "assistant"."""
    ic.poly(*star(x, y, r, r * 0.34, points=4), fill=c)


def _band(ic, d, c, w, gap=0):
    """A thick stroked band (a sheet seen edge-on)."""
    if gap:
        ic.path(d, stroke=GAP, w=w + 2 * gap)
    ic.path(d, stroke=c, w=w)


# ---- analysis and inspection ------------------------------------------------------------------------
@icon("model/accessibility")
def i_accessibility(ic):
    # A part with an overhang: the open floor can be reached from above, the floor under the roof cannot.
    ic.poly((6, 58), (6, 12), (36, 12), (36, 23), (20, 23), (20, 46), (58, 46), (58, 58), fill=P2)
    ic.line((23, 44), (36, 44), c=O2, w=5)
    ic.line((42, 44), (56, 44), c=A3, w=5)
    ic.arrow((49, 5), (49, 37), head=10)


@icon("model/center_of_mass")
def i_center_of_mass(ic):
    ic.path("M 6 30 C 6 12 22 8 34 8 C 50 8 58 18 58 32 C 58 48 48 56 30 56 C 14 56 6 46 6 30 Z", fill=P2)
    ic.circle(32, 32, 15.5, fill=GAP)
    ic.sector(32, 32, 12, 0, 90, fill=A3)
    ic.sector(32, 32, 12, 180, 270, fill=A3)
    ic.circle(32, 32, 12, stroke=A3, w=THIN)


@icon("model/compare")
def i_compare(ic):
    with ic.clip(d_rect(0, 0, 31, 64)):
        ic.rect(6, 14, 52, 38, 7, fill=P2)
    with ic.clip(d_rect(33, 0, 31, 64)):
        ic.rect(6, 7, 52, 50, 7, fill=A2)
    ic.line((32, 4), (32, 60), c=LINE, w=THIN)
    ic.ring(32, 32, 4.6, c=LINE, w=THIN)


@icon("model/curvature_comb")
def i_curvature_comb(ic):
    curve = [(5, 54), (15, 43), (26, 38), (38, 38), (49, 43), (59, 54)]
    tips = [(5, 54), (9, 30), (22, 13), (42, 13), (55, 30), (59, 54)]
    for p, q in list(zip(curve, tips))[1:-1]:
        ic.line(p, q, c=A2, w=2.4)
    ic.spline(*tips, c=A2, w=2.4)
    ic.spline(*curve, c=LINE, w=W)


@icon("model/curvature_map")
def i_curvature_map(ic):
    patch = "M 5 50 Q 8 20 28 9 Q 48 5 59 14 Q 58 42 42 54 Q 22 60 5 50 Z"
    with ic.clip(patch):
        ic.rect(4, 4, 56, 56, fill=A1)
        ic.ellipse(36, 30, 21, 18, fill=A2)
        ic.ellipse(38, 28, 13, 11, fill=A3)
        ic.ellipse(40, 27, 6, 5, fill=O1)


@icon("model/draft_analysis")
def i_draft_analysis(ic):
    with ic.clip(d_poly([(5, 58), (17, 24), (47, 24), (59, 58)])):
        ic.rect(4, 22, 18, 37, fill=A2)
        ic.rect(22, 22, 20, 37, fill=P2)
        ic.rect(42, 22, 18, 37, fill=O2)
    ic.arrow((32, 22), (32, 4), head=10)


@icon("model/environment_map")
def i_environment_map(ic):
    with ic.clip(d_ellipse(32, 32, 26, 26)):
        ic.rect(5, 5, 54, 54, fill=A1)
        ic.path("M 5 36 Q 32 48 59 36 L 59 59 L 5 59 Z", fill=A2)
        ic.path("M 5 36 Q 32 48 59 36", stroke=A3, w=THIN)
        ic.path("M 9 48 Q 32 58 55 48", stroke=A1, w=THIN)
    ic.circle(42, 22, 5.5, fill=A3)


@icon("model/graph")
def i_graph(ic):
    n0, n1, n2, n3 = (11, 32), (33, 12), (33, 52), (54, 32)
    for p, q in ((n0, n1), (n0, n2), (n1, n3), (n2, n3)):
        ic.line(p, q, c=LINE, w=THIN)
    ic.dot(*n0, r=7.5, c=P3, gap=1.4)
    for p in (n1, n2, n3):
        ic.dot(*p, r=7.5, c=A2, gap=1.4)


# ---- assembly ---------------------------------------------------------------------------------------
@icon("model/activate")
def i_activate(ic):
    ic.box(9, 22, 32, 30, d=11, front=A2, top=A1, side=A3)
    ic.badge(48, 48, "dot")


@icon("model/finish_edit")
def i_finish_edit(ic):
    ic.box(9, 22, 32, 30, d=11)
    ic.badge(48, 48, "check")


@icon("model/align")
def i_align(ic):
    ic.line((8, 5), (8, 59), c=A3)
    ic.rect(14, 10, 24, 18, 2, fill=P2)
    ic.rect(14, 36, 44, 18, 2, fill=A2)


@icon("model/as_built")
def i_as_built(ic):
    ic.box(5, 26, 23, 28, d=8)
    ic.box(28, 26, 23, 28, d=8, front=P3, top=P2, side=GUIDE)
    ic.ring(28, 40, 8, c=A3, w=3.4, gap=1.4)
    ic.dot(28, 40, 3)


@icon("model/break")
def i_break_link(ic):
    ic.path("M 25 20 L 17 20 A 12 12 0 0 0 17 44 L 25 44", stroke=LINE, w=6)
    ic.path("M 39 20 L 47 20 A 12 12 0 0 1 47 44 L 39 44", stroke=A3, w=6)
    for sx, sy in ((32, 5), (32, 59)):
        k = 1 if sy < 32 else -1
        ic.line((32, sy), (32, sy + 9 * k), c=A3, w=3)
        ic.line((22, sy + 2 * k), (25, sy + 9 * k), c=A3, w=3)
        ic.line((42, sy + 2 * k), (39, sy + 9 * k), c=A3, w=3)


@icon("model/chain")
def i_chain(ic):
    ic.rect(5, 18, 32, 28, 14, stroke=LINE, sw=6)
    ic.path(d_rect(27, 18, 32, 28, 14), stroke=GAP, w=6 + 2.8)
    ic.rect(27, 18, 32, 28, 14, stroke=A3, sw=6)
    ic.arc(23, 32, 14, -64, -26, c=LINE, w=6, gap=1.4)


@icon("model/cam")
def i_cam(ic):
    ic.ellipse(30, 41, 20, 14, rot=30, fill=P2)
    ic.dot(25, 44, 4, c=INK)
    ic.rect(18, 18, 26, 7, 2, fill=A2)
    ic.rect(27, 4, 8, 16, 2, fill=A2)


@icon("model/capture")
def i_capture(ic):
    ic.box(17, 26, 22, 22, d=8)
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        cx, cy = 32 - 26 * sx, 32 - 26 * sy
        ic.line((cx, cy + 12 * sy), (cx, cy), (cx + 12 * sx, cy), c=A3)


@icon("model/colored_components")
def i_colored_components(ic):
    ic.box(8, 34, 22, 20, d=7, front=A2, top=A1, side=A3)
    ic.box(30, 34, 22, 20, d=7, front=O2, top=O1, side=O3)
    ic.box(19, 14, 22, 20, d=7, front=Y2, top=Y1, side=Y3)


@icon("model/constrain")
def i_constrain(ic):
    ic.rect(4, 10, 13, 44, 2, fill=P2)
    ic.rect(47, 10, 13, 44, 2, fill=P2)
    ic.line((17, 10), (17, 54), c=A3, w=4)
    ic.line((47, 10), (47, 54), c=A3, w=4)
    ic.arrow((21, 32), (31, 32), head=8, w=3.4)
    ic.arrow((43, 32), (33, 32), head=8, w=3.4)


def _contact_pair(ic, joined=True):
    ic.rect(5, 10, 27, 44, 3, fill=P2)
    ic.rect(32, 22, 27, 32, 3, fill=P3)
    if joined:
        ic.line((32, 24), (32, 52), c=A3, w=5, gap=1.2)
    else:
        ic.line((32, 6), (32, 58), c=GAP, w=4)


@icon("model/contact_all")
def i_contact_all(ic):
    _contact_pair(ic)
    ic.badge(48, 48, "check")


@icon("model/contact_new")
def i_contact_new(ic):
    _contact_pair(ic)
    ic.badge(48, 48, "plus")


@icon("model/contact_off")
def i_contact_off(ic):
    _contact_pair(ic, joined=False)
    ic.badge(48, 48, "cross")


@icon("model/contact_sets")
def i_contact_sets(ic):
    ic.rect(12, 15, 20, 34, 3, fill=P2)
    ic.rect(32, 25, 20, 24, 3, fill=P3)
    ic.line((32, 27), (32, 47), c=A3, w=5, gap=1.2)
    ic.rect(4, 6, 56, 52, 9, stroke=A3, sw=THIN, dash=(6, 5))


@icon("model/collision_auto")
def i_collision_auto(ic):
    ic.poly((12, 50), (12, 24), (26, 24), (26, 36), (44, 36), (44, 50), fill=P2)
    ic.dashed((6, 56), (6, 18), (30, 18), (50, 34), (50, 56), c=A3, close=True)
    _sparkle(ic, 48, 14, 11)


def _scope_parts(ic, top=False, left=False, right=False):
    for x, y, on in ((19, 9, top), (6, 29, left), (32, 29, right)):
        f, t, sd = ic.tones(on)
        ic.box(x, y, 20, 15, d=5, front=f, top=t, side=sd)


@icon("model/drag_scope_assembly")
def i_drag_scope_assembly(ic):
    _scope_parts(ic, True, True, True)
    ic.arrow((8, 54), (56, 54), both=True, head=8)


@icon("model/drag_scope_subassembly")
def i_drag_scope_subassembly(ic):
    _scope_parts(ic, False, True, True)
    ic.arrow((8, 54), (56, 54), both=True, head=8)


@icon("model/drag_scope_joint")
def i_drag_scope_joint(ic):
    _scope_parts(ic, False, False, True)
    ic.dot(29, 36.5, 4.6, gap=1.4)
    ic.arc_arrow(29, 30, 26, -125, -55, both=True, head=8)


@icon("model/drag_scope_none")
def i_drag_scope_none(ic):
    _scope_parts(ic)
    ic.arrow((8, 54), (56, 54), both=True, head=8, c=GUIDE)
    ic.cross(32, 54, 5.5, gap=1.4)


@icon("model/drive")
def i_drive(ic):
    ic.line((22, 44), (51, 15), c=P3, w=10)
    ic.arc_arrow(22, 44, 24, -25, 105, gap=1.4)
    ic.circle(22, 44, 13.4, fill=GAP)
    ic.circle(22, 44, 12, fill=A2)
    ic.poly((18.5, 38), (18.5, 50), (28.5, 44), fill=GAP)


@icon("model/explode")
def i_explode(ic):
    ic.slab(3, 6, 36, 10, skew=8, fill=A2)
    ic.slab(3, 27, 36, 10, skew=8, fill=P2)
    ic.slab(3, 48, 36, 10, skew=8, fill=A2)
    ic.arrow((55, 28), (55, 5), head=8)
    ic.arrow((55, 36), (55, 59), head=8)


@icon("model/fastener")
def i_fastener(ic):
    ic.poly((14, 10), (18, 5), (46, 5), (50, 10), (50, 19), (14, 19), fill=P3)
    with ic.clip(d_poly([(25, 19), (39, 19), (39, 54), (35, 60), (29, 60), (25, 54)])):
        ic.rect(22, 19, 20, 41, fill=A2)
        for y in (29, 38, 47, 56):
            ic.line((23, y + 2), (41, y - 3), c=A1, w=2.4)


@icon("model/gear")
def i_gear(ic):
    ic.gear(32, 32, 28, teeth=10, depth=6.5, fill=A2)


# ---- construction axes --------------------------------------------------------------------------------
@icon("model/axis_edge")
def i_axis_edge(ic):
    ic.box(7, 24, 34, 28, d=12)
    ic.axis((41, 3), (41, 61), w=3.4)
    ic.line((41, 24), (41, 52), c=A3, w=4.6)


@icon("model/axis_normal_to_face")
def i_axis_normal_to_face(ic):
    ic.slab(3, 36, 46, 20, skew=12, fill=P2)
    ic.line((32, 46), (32, 37), (40, 37), c=INK, w=2)
    ic.axis((32, 4), (32, 46), w=3.4)
    ic.dot(32, 46, 4.2, gap=1.2)


@icon("model/axis_through_cylinder")
def i_axis_through_cylinder(ic):
    ic.cyl(32, 19, 18, 30)
    ic.axis((32, 3), (32, 61), w=3.4)


@icon("model/axis_two_planes")
def i_axis_two_planes(ic):
    ic.poly((25, 44), (39, 24), (39, 40), (25, 60), fill=P3)
    ic.poly((4, 44), (18, 24), (60, 24), (46, 44), fill=P2)
    ic.poly((25, 44), (25, 22), (39, 2), (39, 24), fill=P3)
    ic.line((16.6, 56), (47.4, 12), c=GAP, w=3.4 + 2.4)
    ic.axis((16.6, 56), (47.4, 12), w=3.4)


@icon("model/axis_two_points")
def i_axis_two_points(ic):
    ic.axis((5, 55), (59, 9), w=3.4)
    ic.dot(18, 44, 6, gap=1.6)
    ic.dot(46, 20, 6, gap=1.6)


# ---- solid features -----------------------------------------------------------------------------------
@icon("model/boss")
def i_boss(ic):
    ic.slab(4, 40, 46, 18, skew=10, fill=P2)
    ic.cyl(32, 14, 13, 32, body=A2, top=A1)
    ic.ellipse(32, 14, 6, 2.4, fill=A3)


@icon("model/boundary_fill")
def i_boundary_fill(ic):
    ic.rect(20, 20, 24, 24, fill=A2)
    for v in (20, 44):
        ic.line((v, 5), (v, 59), c=LINE, w=THIN)
        ic.line((5, v), (59, v), c=LINE, w=THIN)


@icon("model/bounding_solid")
def i_bounding_solid(ic):
    ic.rect(7, 13, 50, 38, fill=A1)
    ic.poly((10, 48), (10, 16), (25, 16), (25, 33), (54, 33), (54, 48), fill=P3)
    ic.rect(7, 13, 50, 38, stroke=A3, sw=THIN, dash=(5, 4.5))


@icon("model/delete_face")
def i_delete_face(ic):
    ic.poly((9, 23), (20, 12), (54, 12), (43, 23), fill=P1)
    ic.poly((43, 23), (54, 12), (54, 43), (43, 54), fill=P3)
    ic.rect(10.5, 24.5, 31, 28, stroke=A3, sw=THIN, dash=(4.5, 4.5))
    ic.cross(26, 38.5, 7)


@icon("model/dogbone")
def i_dogbone(ic):
    ic.rect(5, 8, 54, 48, 3, fill=P2)
    ic.rect(17, 4, 30, 32, fill=GAP)
    for x, a0 in ((17, 90), (47, 180)):
        ic.circle(x, 36, 7, fill=GAP)
        ic.circle(x, 36, 7, stroke=A3, w=THIN)


@icon("model/dome")
def i_dome(ic):
    ic.cyl(32, 33, 23, 17)
    ic.path("M 9 33 A 23 22 0 0 1 55 33 A 23 8.3 0 0 1 9 33 Z", fill=A2)
    ic.arc(32, 33, 15, 105, 160, c=A1, w=THIN, ry=14)


@icon("model/draft")
def i_draft(ic):
    ic.poly((9, 56), (25, 10), (56, 10), (56, 56), fill=P2)
    ic.dashed((9, 56), (9, 6))
    ic.line((9, 56), (25, 10), c=A3, w=5)
    ic.arc(9, 56, 30, 90, 71, c=A3, w=THIN)


@icon("model/emboss")
def i_emboss(ic):
    ic.box(7, 24, 38, 30, d=11)
    ic.poly(*star(27.5, 41.5, 12, 5.4), fill=A3)
    ic.poly(*star(26, 39.5, 12, 5.4), fill=A2)


# ---- surface -----------------------------------------------------------------------------------------
@icon("model/blend_surface")
def i_blend_surface(ic):
    ic.poly((3, 34), (13, 16), (24, 16), (14, 34), fill=P2)
    ic.poly((40, 56), (50, 38), (61, 38), (51, 56), fill=P2)
    ic.path("M 14 34 C 28 34 26 56 40 56 L 50 38 C 36 38 38 16 24 16 Z", fill=A2)


@icon("model/boundary")
def i_boundary(ic):
    ic.path("M 7 46 Q 18 30 11 12 Q 34 22 55 9 Q 47 30 58 52 Q 32 40 7 46 Z", fill=A1, stroke=A3, w=W)


@icon("model/edge_continuity")
def i_edge_continuity(ic):
    _band(ic, "M 7 52 C 13 36 22 27 32 27", P2, 10)
    _band(ic, "M 32 27 C 42 27 51 36 57 52", P3, 10)
    ic.line((32, 14), (32, 40), c=A3, w=W, gap=1.4)


@icon("model/extend_law")
def i_extend_law(ic):
    ic.rect(5, 10, 23, 44, fill=P2)
    ic.path("M 28 10 L 40 10 C 60 20 36 40 56 54 L 28 54 Z", fill=A1)
    ic.path("M 40 10 C 60 20 36 40 56 54", stroke=A3, w=W)
    ic.arrow((29, 32), (43, 32), head=7, w=3)


@icon("model/face_offset_curve")
def i_face_offset_curve(ic):
    ic.rect(5, 8, 54, 48, 6, fill=P2)
    ic.spline((11, 34), (24, 20), (38, 22), (53, 14), c=INK, w=THIN)
    ic.spline((11, 50), (25, 36), (39, 38), (53, 30), c=A3, w=W)


# ---- sheet metal -------------------------------------------------------------------------------------
@icon("model/bendtable")
def i_bendtable(ic):
    with ic.clip(d_rect(5, 6, 44, 40, 5)):
        ic.rect(5, 6, 44, 40, fill=P2)
        ic.rect(5, 6, 44, 11, fill=P3)
        for y in (17, 27, 37):
            ic.line((5, y), (49, y), c=GAP, w=2)
        ic.line((22, 6), (22, 46), c=GAP, w=2)
    _band(ic, "M 28 56 L 46 56 Q 56 56 56 46 L 56 30", A3, 6, gap=2)


@icon("model/convert_sheet")
def i_convert_sheet(ic):
    ic.box(3, 28, 18, 20, d=6)
    ic.arrow((29, 36), (41, 36), head=8, w=3.6)
    ic.path("M 44 14 L 50 14 L 50 46 L 61 46 L 61 52 L 52 52 A 8 8 0 0 1 44 44 Z", fill=A2)


@icon("model/flange")
def i_flange(ic):
    ic.rect(5, 45, 35, 10, fill=P2)
    ic.path("M 40 45 L 40 55 L 45 55 A 10 10 0 0 0 55 45 L 55 9 L 45 9 L 45 45 Z", fill=A2)


@icon("model/hem")
def i_hem(ic):
    ic.rect(5, 34, 40, 10, fill=P2)
    ic.path("M 45 44 A 12 12 0 0 0 45 20 L 20 20 L 20 30 L 45 30 A 2 2 0 0 1 45 34 Z", fill=A2)


@icon("model/fold")
def i_fold(ic):
    # Seen from above: the right half of a sheet turns up about the bend line.
    ic.rect(4, 14, 25, 40, fill=P2)
    ic.poly((29, 14), (48, 5), (48, 45), (29, 54), fill=A2)
    ic.dashed((29, 5), (29, 60), c=A3)
    ic.arrow((57, 44), (57, 14), head=9)


@icon("model/flat")
def i_flat_pattern(ic):
    ic.rect(21, 5, 22, 54, fill=A2)
    ic.rect(5, 21, 54, 22, fill=A2)
    ic.rect(21, 21, 22, 22, fill=P2)
    ic.rect(21, 21, 22, 22, stroke=GAP, sw=2)


# ---- frames ------------------------------------------------------------------------------------------
def _tube(ic, x0, x1):
    ic.rect(x0, 12, x1 - x0, 40, fill=P1)
    ic.rect(x0, 12, x1 - x0, 9, fill=P3)
    ic.rect(x0, 43, x1 - x0, 9, fill=P3)


@icon("model/end_cap")
def i_end_cap(ic):
    _tube(ic, 6, 46)
    ic.rect(46, 12, 11, 40, fill=A2)


@icon("model/end_cap_inward")
def i_end_cap_inward(ic):
    _tube(ic, 4, 58)
    ic.rect(26, 21, 10, 22, fill=A2)
    ic.arrow((60, 32), (40, 32), head=9)


@icon("model/end_cap_outward")
def i_end_cap_outward(ic):
    _tube(ic, 4, 32)
    ic.rect(32, 12, 10, 40, fill=A2)
    ic.arrow((45, 32), (61, 32), head=9)


@icon("model/end_plate")
def i_end_plate(ic):
    ic.rect(7, 5, 50, 54, 5, fill=A2)
    for x in (16, 48):
        for y in (14, 50):
            ic.circle(x, y, 4, fill=GAP)
    ic.rect(23, 19, 18, 6, fill=P1)
    ic.rect(29, 25, 6, 14, fill=P1)
    ic.rect(23, 39, 18, 6, fill=P1)


@icon("model/frame_cope")
def i_frame_cope(ic):
    ic.path(d_ellipse(18, 32, 14, 14) + " " + d_ellipse(18, 32, 7, 7), fill=P2, evenodd=True)
    ic.path("M 60 20 L 29.9 20 A 16.5 16.5 0 0 1 29.9 44 L 60 44 Z", fill=A2)
    ic.arc(18, 32, 16.5, 46.7, -46.7, c=A3, w=THIN)


@icon("model/frame_member")
def i_frame_member(ic):
    ic.box(6, 30, 26, 26, d=22, front=A2, top=A1, side=A3)
    ic.rect(13, 37, 12, 12, fill=A3)


@icon("model/frame_plate")
def i_frame_plate(ic):
    ic.slab(3, 42, 46, 17, skew=12, fill=A2)
    for x, y in ((12, 54.5), (40, 54.5), (23, 46.5), (51, 46.5)):
        ic.ellipse(x, y, 4, 2.4, fill=GAP)
    ic.box(24, 12, 14, 39, d=6)


@icon("model/gusset")
def i_gusset(ic):
    ic.rect(6, 5, 14, 53, fill=P2)
    ic.rect(20, 44, 38, 14, fill=P3)
    ic.poly((20, 44), (20, 14), (50, 44), fill=A2)


def _gusset_side(ic, x):
    ic.rect(5, 46, 54, 12, 2, fill=P2)
    ic.rect(x, 10, 14, 36, fill=A2)
    ic.axis((32, 3), (32, 46), c=GUIDE)


@icon("model/gusset_side_negative")
def i_gusset_side_negative(ic):
    _gusset_side(ic, 16.5)


@icon("model/gusset_side_center")
def i_gusset_side_center(ic):
    _gusset_side(ic, 25)


@icon("model/gusset_side_positive")
def i_gusset_side_positive(ic):
    _gusset_side(ic, 33.5)


# ---- documents, sketch helpers and utilities ----------------------------------------------------------
@icon("model/agent_chat")
def i_agent_chat(ic):
    ic.rect(5, 7, 54, 38, 10, fill=P2)
    ic.poly((14, 40), (14, 58), (32, 43), fill=P2)
    _sparkle(ic, 32, 26, 15)


@icon("model/appearance")
def i_appearance(ic):
    with ic.clip(d_ellipse(32, 32, 26, 26)):
        ic.rect(5, 5, 54, 54, fill=P2)
        ic.poly((59, 5), (59, 59), (5, 59), fill=A2)
        ic.line((57, 7), (7, 57), c=GAP, w=2.4)
    ic.arc(32, 32, 17, 110, 160, c=P1, w=THIN)
    ic.arc(32, 32, 17, -70, -20, c=A1, w=THIN)


@icon("model/camera")
def i_camera(ic):
    ic.rect(21, 9, 22, 12, 3, fill=P3)
    ic.rect(5, 17, 54, 38, 6, fill=P2)
    ic.circle(32, 36, 14, fill=GAP)
    ic.circle(32, 36, 11.6, fill=P3)
    ic.circle(32, 36, 6, fill=A2)


@icon("model/canvas")
def i_canvas(ic):
    ic.rect(5, 9, 54, 46, 4, fill=P2)
    with ic.clip(d_rect(10, 14, 44, 36)):
        ic.rect(10, 14, 44, 36, fill=A1)
        ic.poly((8, 52), (25, 27), (36, 42), (42, 35), (56, 52), fill=A2)
    ic.circle(43, 23, 5, fill=A3)


@icon("model/decal")
def i_decal(ic):
    ic.box(6, 22, 40, 34, d=11)
    ic.rect(13, 29, 26, 20, 3, fill=A2)
    ic.circle(26, 39, 6, fill=A1)


@icon("model/checkpoint")
def i_checkpoint(ic):
    ic.poly((16, 8), (55, 8), (46, 21), (55, 34), (16, 34), fill=A2)
    ic.check(32, 21, 6.5, c=GAP, w=3.6)
    ic.line((13, 6), (13, 59), c=LINE, w=5)


@icon("model/compute")
def i_compute(ic):
    ic.arc_arrow(32, 32, 23, 165, 25, head=10)
    ic.arc_arrow(32, 32, 23, -15, -155, head=10)
    ic.rect(23, 23, 18, 18, 3, fill=P2)


@icon("model/configuration_table")
def i_configuration_table(ic):
    with ic.clip(d_rect(5, 8, 54, 48, 5)):
        ic.rect(5, 8, 54, 48, fill=P2)
        ic.rect(5, 8, 54, 12, fill=P3)
        ic.rect(5, 32, 54, 12, fill=A2)
        for y in (20, 32, 44):
            ic.line((5, y), (59, y), c=GAP, w=2)
        ic.line((24, 8), (24, 56), c=GAP, w=2)


@icon("model/cut")
def i_cut(ic):
    ic.line((23, 43), (45, 5), c=LINE)
    ic.line((41, 43), (19, 5), c=LINE, gap=1.4)
    ic.circle(18, 50, 7.5, stroke=A3)
    ic.circle(46, 50, 7.5, stroke=A3)


@icon("model/dots")
def i_dots(ic):
    for x in (12, 32, 52):
        ic.dot(x, 32, 6, c=LINE)


@icon("model/dxf")
def i_dxf(ic):
    ic.sheet(11, 5, 42, 54)
    ic.line((19, 33), (19, 14), (30, 14), (30, 22), (41, 22), (41, 33), c=A3, w=THIN, close=True)
    ic.text("DXF", 19.3, 40, size=11, c=INK, w=2.4)


@icon("model/edit")
def i_edit(ic):
    ic.poly((17.8, 37.8), (26.2, 46.2), (54.2, 18.2), (45.8, 9.8), fill=A2)
    ic.poly((41.8, 13.8), (50.2, 22.2), (54.2, 18.2), (45.8, 9.8), fill=A3)
    ic.poly((17.8, 37.8), (26.2, 46.2), (11, 53), fill=P3)
    ic.line((28, 57), (55, 57), c=LINE, w=THIN)


@icon("model/eraser")
def i_eraser(ic):
    ic.poly((25.5, 20.5), (42.5, 37.5), (54.5, 25.5), (37.5, 8.5), fill=A2)
    ic.poly((14.5, 31.5), (31.5, 48.5), (42.5, 37.5), (25.5, 20.5), fill=P3)
    ic.line((38, 55), (58, 55), c=A3)
    ic.dashed((7, 55), (30, 55))


@icon("model/export")
def i_export(ic):
    ic.sheet(6, 5, 38, 54)
    ic.arrow((24, 36), (57, 36), gap=1.6, head=11)


@icon("model/feature_group")
def i_feature_group(ic):
    ic.rect(7, 9, 22, 12, 3, fill=A3)
    ic.rect(4, 18, 56, 34, 7, fill=GAP)
    ic.rect(4.5, 18.5, 55, 33, 7, stroke=A3, sw=THIN)
    for x in (10, 25.5, 41):
        ic.rect(x, 28, 13, 14, 2, fill=P2)


@icon("model/filter")
def i_filter(ic):
    ic.poly((7, 10), (57, 10), (38, 33), (38, 50), (26, 56), (26, 33), fill=A2, stroke=A2, w=3)


@icon("model/folder")
def i_folder(ic):
    ic.folder(fill=A2, back=A3)
