"""Welding: weld types, groove preparations, bead ends and faces, extents, flags and states.

Most are schematic cross-sections: the plates in grey, the weld metal in the accent tones.
"""
from lib import *  # noqa: F401,F403


# ---- helpers ----------------------------------------------------------------------------------------
def _ripples(ic, shape, xs, cy, r, c, w=2.6):
    """Bead ripples: arcs bulging right, kept inside the path `shape` (erasing ones need no clip)."""
    if c == GAP:
        for x in xs:
            ic.path(d_arc(x, cy, r, -62, 62), stroke=c, w=w)
        return
    with ic.clip(shape):
        for x in xs:
            ic.path(d_arc(x, cy, r, -62, 62), stroke=c, w=w)


def _bead(ic, x0, x1, cy, h, fill=A2, rip=A1):
    """A weld bead seen from above: a round-ended bar with ripples."""
    shape = d_rect(x0, cy - h / 2, x1 - x0, h, h / 2)
    ic.path(shape, fill=fill)
    xs = []
    x = x0 + 1
    while x < x1 - h * 0.9:
        xs.append(x)
        x += 8.5
    _ripples(ic, shape, xs, cy, h * 0.62, rip)


def _groove(ic, d):
    """A butt joint in section: one plate with the groove shape `d` filled with weld metal."""
    ic.rect(4, 20, 56, 24, fill=P2)
    ic.path(d, fill=A2)


def _sheets(ic, y=20, h=12, x=5, w=54):
    """Two lapped sheets in section, the top one lighter."""
    ic.rect(x, y, w, h, fill=P2)
    ic.rect(x, y + h, w, h, fill=P3)


CAP_V = "M 18 26 Q 32 15 46 26 L 34.5 46 L 29.5 46 Z"  # a V weld with a crown, plates at 26..46


def _state_base(ic, weld=True):
    ic.rect(5, 26, 54, 20, fill=P2)
    if weld:
        ic.path(CAP_V, fill=A2)


def _flat_corner(ic):
    """The two plates of a fillet joint as one bold angle."""
    ic.line((10, 6), (10, 54), (58, 54), c=LINE, w=NAV)


def _flat_tee(ic, top=8):
    ic.line((6, 52), (58, 52), c=LINE, w=NAV)
    ic.line((32, top), (32, 52), c=LINE, w=NAV)


def _flat_symbol(ic):
    """The weld symbol skeleton: arrow line, reference line, a fillet mark."""
    ic.line((22, 32), (59, 32), c=LINE, w=NAV)
    ic.arrow((22, 32), (6, 57), c=LINE, w=NAV, head=10)
    ic.poly((39, 32), (39, 14), (57, 32), fill=LINE)


# ---- flat: sides, corners, ends ---------------------------------------------------------------------
@icon("flat/weld_both_sides")
def i_both_sides(ic):
    _flat_tee(ic)
    ic.poly((27.5, 47.5), (27.5, 27), (8, 47.5), fill=LINE)
    ic.poly((36.5, 47.5), (36.5, 27), (56, 47.5), fill=LINE)


@icon("flat/weld_flip_side")
def i_flip_side(ic):
    _flat_tee(ic, top=26)
    ic.poly((27.5, 47.5), (27.5, 31), (11, 47.5), fill=LINE)
    ic.line((38.5, 45.8), (38.5, 34), (50, 45.8), c=LINE, w=3.4, close=True)
    ic.arc_arrow(32, 25, 19, 165, 22, c=LINE, w=4, head=9)


@icon("flat/weld_corner_mitre")
def i_corner_mitre(ic):
    ic.line((9, 29), (35, 29), (35, 55), c=LINE, w=NAV)
    ic.poly((9, 8), (56, 8), (56, 55), (44, 55), (44, 20), (9, 20), fill=LINE)
    ic.line((41, 23), (59, 5), c=GAP, w=3.2)


@icon("flat/weld_corner_wrap")
def i_corner_wrap(ic):
    ic.line((9, 29), (35, 29), (35, 55), c=LINE, w=NAV)
    ic.path("M 9 8 L 40 8 A 16 16 0 0 1 56 24 L 56 55 L 44 55 L 44 24 A 4 4 0 0 0 40 20 L 9 20 Z", fill=LINE)


@icon("flat/weld_end_rounded")
def i_end_rounded(ic):
    shape = "M 4 20 L 46 20 A 12 12 0 0 1 46 44 L 4 44 Z"
    ic.path(shape, fill=LINE)
    _ripples(ic, shape, (2, 13, 24, 35), 32, 15, GAP, w=3)


@icon("flat/weld_end_square")
def i_end_square(ic):
    shape = "M 4 20 L 58 20 L 58 44 L 4 44 Z"
    ic.path(shape, fill=LINE)
    _ripples(ic, shape, (2, 13, 24, 35), 32, 15, GAP, w=3)


@icon("flat/weld_end_tapered")
def i_end_tapered(ic):
    shape = "M 4 20 L 30 20 L 60 32 L 30 44 L 4 44 Z"
    ic.path(shape, fill=LINE)
    _ripples(ic, shape, (2, 13), 32, 15, GAP, w=3)


# ---- flat: extents ----------------------------------------------------------------------------------
@icon("flat/weld_extent_chain")
def i_extent_chain(ic):
    ic.line((5, 32), (59, 32), c=LINE, w=NAV)
    for x in (5, 25.5, 46):
        ic.rect(x, 14, 13, 10, 4, fill=LINE)
        ic.rect(x, 40, 13, 10, 4, fill=LINE)


@icon("flat/weld_extent_staggered")
def i_extent_staggered(ic):
    ic.line((5, 32), (59, 32), c=LINE, w=NAV)
    for x in (5, 32):
        ic.rect(x, 14, 13, 10, 4, fill=LINE)
        ic.rect(x + 14, 40, 13, 10, 4, fill=LINE)


@icon("flat/weld_tangent_chain")
def i_tangent_chain(ic):
    ic.path("M 6 50 L 20 50 A 16 16 0 0 0 36 34 L 36 30 A 16 16 0 0 1 52 14 L 58 14", stroke=LINE, w=NAV)
    for x, y in ((20, 50), (36, 32), (52, 14)):
        ic.ring(x, y, 5, c=LINE, w=3.2, gap=1.2)


# ---- flat: face shapes ------------------------------------------------------------------------------
@icon("flat/weld_face_flat")
def i_face_flat(ic):
    _flat_corner(ic)
    ic.poly((15, 49), (15, 17), (47, 49), fill=LINE)


@icon("flat/weld_face_convex")
def i_face_convex(ic):
    _flat_corner(ic)
    ic.path("M 15 49 L 15 17 A 32 32 0 0 1 47 49 Z", fill=LINE)


@icon("flat/weld_face_concave")
def i_face_concave(ic):
    _flat_corner(ic)
    ic.path("M 15 49 L 15 17 A 40 40 0 0 0 47 49 Z", fill=LINE)


@icon("flat/weld_face_blended")
def i_face_blended(ic):
    _flat_corner(ic)
    ic.path("M 15 49 L 15 9 C 15 36 28 49 55 49 Z", fill=LINE)


@icon("flat/weld_tint_concave")
def i_tint_concave(ic):
    _flat_corner(ic)
    ic.path("M 16 22 A 38 38 0 0 0 43 49", stroke=LINE, w=4)
    ic.circle(23, 41, 5, fill=LINE)
    ic.path("M 44 8 C 36 20 36 26 44 26 C 52 26 52 20 44 8 Z", fill=LINE)


# ---- flat: flags ------------------------------------------------------------------------------------
@icon("flat/weld_flag_all_around")
def i_flag_all_around(ic):
    _flat_symbol(ic)
    ic.ring(22, 32, 8, c=LINE, w=4, gap=1.5)


@icon("flat/weld_flag_field")
def i_flag_field(ic):
    _flat_symbol(ic)
    ic.line((22, 32), (22, 7), c=LINE, w=NAV)
    ic.poly((22, 5), (35, 11), (22, 17), fill=LINE, stroke=LINE, w=2)


@icon("flat/weld_flag_tack")
def i_flag_tack(ic):
    ic.line((5, 32), (59, 32), c=LINE, w=3.6)
    for x in (18, 46):
        ic.dot(x, 32, 8.5, c=LINE, gap=2)


# ---- flat: what to show -----------------------------------------------------------------------------
@icon("flat/weld_show_passes")
def i_show_passes(ic):
    ic.poly((7, 10), (57, 10), (32, 57), fill=LINE)
    ic.line((4, 25), (60, 25), c=GAP, w=3)
    ic.line((4, 40), (60, 40), c=GAP, w=3)
    ic.line((32, 8), (32, 25), c=GAP, w=3)


@icon("flat/weld_show_penetration")
def i_show_penetration(ic):
    ic.line((5, 30), (59, 30), c=LINE, w=NAV)
    ic.path("M 15 25.5 A 17 15 0 0 1 49 25.5 Z", fill=LINE)
    ic.path("M 21 34.5 A 11 19 0 0 0 43 34.5 Z", fill=LINE)


@icon("flat/weld_show_section")
def i_show_section(ic):
    ic.rect(5, 23, 54, 18, 9, fill=LINE)
    ic.line((30, 8), (30, 56), c=LINE, w=4, gap=2.2)
    ic.arrow((30, 8), (48, 8), c=LINE, w=4, head=9)
    ic.arrow((30, 56), (48, 56), c=LINE, w=4, head=9)


# ---- the command and its helpers --------------------------------------------------------------------
@icon("model/weld")
def i_weld(ic):
    ic.rect(5, 40, 54, 17, fill=P2)
    ic.path("M 19 40 Q 32 30 45 40 L 34.5 57 L 29.5 57 Z", fill=A2)
    ic.line((57, 5), (48, 14), c=P3, w=8)
    ic.line((48, 14), (40, 22), c=A3, w=4)
    ic.poly(*star(34, 27, 10, 4, points=4, rot=45), fill=A1, stroke=A3, w=2)


@icon("model/weld_backing_run")
def i_backing_run(ic):
    ic.path("M 20 46 A 12 9 0 0 0 44 46 Z", fill=A3)
    ic.rect(4, 22, 56, 24, fill=P2)
    ic.path("M 17 22 Q 32 12 47 22 L 34.5 46 L 29.5 46 Z", fill=A1)


@icon("model/weld_convert")
def i_convert(ic):
    ic.poly((4, 52), (4, 26), (26, 52), fill=P3)
    ic.poly((38, 52), (38, 26), (60, 52), fill=A2)
    ic.arrow((14, 14), (48, 14), head=10)


@icon("model/weld_define")
def i_define(ic):
    ic.rect(6, 4, 13, 34, fill=P3)
    ic.rect(6, 38, 52, 10, fill=P2)
    ic.poly((19, 14), (19, 38), (43, 38), fill=A2)
    ic.line((19, 52), (19, 60), c=LINE, w=THIN)
    ic.line((43, 52), (43, 60), c=LINE, w=THIN)
    ic.arrow((19, 56), (43, 56), both=True, head=7, w=3.2)


@icon("model/weld_folder")
def i_folder(ic):
    ic.folder()
    _bead(ic, 13, 51, 39, 13)


@icon("model/weld_folder_tack")
def i_folder_tack(ic):
    ic.folder()
    for x in (19, 32, 45):
        ic.dot(x, 39, 5, c=A2)


@icon("model/weld_new_bead")
def i_new_bead(ic):
    ic.rect(5, 8, 54, 20, fill=P2)
    ic.rect(5, 28, 54, 20, fill=P3)
    _bead(ic, 9, 47, 28, 12)
    ic.badge(48, 48, "plus")


@icon("model/weld_symbol")
def i_symbol(ic):
    ic.line((24, 34), (52, 34), c=LINE)
    ic.line((60, 26), (52, 34), (60, 42), c=LINE)
    ic.arrow((24, 34), (6, 56), c=LINE, head=10)
    ic.poly((31, 31), (31, 14), (48, 31), fill=A2)


# ---- states -----------------------------------------------------------------------------------------
@icon("model/weld_state_clash")
def i_state_clash(ic):
    _state_base(ic)
    ic.rect(23, 4, 18, 26, fill=P3)
    with ic.clip(CAP_V):
        ic.rect(23, 4, 18, 26, fill=A3)
    ic.badge(50, 50, "cross")


@icon("model/weld_state_lost_reference")
def i_state_lost_reference(ic):
    ic.rect(5, 26, 27, 20, fill=P2)
    ic.rect(34, 27.5, 23.5, 17, stroke=GUIDE, sw=THIN, dash=(4, 4.5))
    ic.path(CAP_V, fill=GAP)
    ic.path(CAP_V, fill=A2)
    ic.cross(46, 12, 6, c=A3)


@icon("model/weld_state_no_mass")
def i_state_no_mass(ic):
    _state_base(ic, weld=False)
    ic.path(CAP_V, fill=GAP)
    ic.path("M 19.5 26.5 Q 32 17.5 44.5 26.5 L 33.5 44.5 L 30.5 44.5 Z", stroke=A3, w=3)


@icon("model/weld_state_tight")
def i_state_tight(ic):
    ic.rect(5, 30, 54, 22, fill=P2)
    ic.path("M 26 30 Q 32 24 38 30 L 34.5 52 L 29.5 52 Z", fill=A2)
    ic.arrow((5, 15), (25, 15), head=10)
    ic.arrow((59, 15), (39, 15), head=10)


# ---- groove preparations ----------------------------------------------------------------------------
@icon("model/weld_groove_square")
def i_groove_square(ic):
    _groove(ic, d_rect(28, 20, 8, 24))


@icon("model/weld_groove_v")
def i_groove_v(ic):
    _groove(ic, d_poly([(17, 20), (47, 20), (34.5, 44), (29.5, 44)]))


@icon("model/weld_groove_bevel")
def i_groove_bevel(ic):
    _groove(ic, d_poly([(26, 20), (46, 20), (31.5, 44), (26, 44)]))


@icon("model/weld_groove_u")
def i_groove_u(ic):
    _groove(ic, "M 18 20 L 21 29 A 11 11 0 0 0 29.5 39.7 L 29.5 44 L 34.5 44 L 34.5 39.7 A 11 11 0 0 0 43 29 L 46 20 Z")


@icon("model/weld_groove_j")
def i_groove_j(ic):
    _groove(ic, "M 26 20 L 26 44 L 31.5 44 L 31.5 39.9 A 11 11 0 0 0 42 29 L 45 20 Z")


@icon("model/weld_groove_x")
def i_groove_x(ic):
    _groove(ic, d_poly([(18, 20), (46, 20), (35, 32), (46, 44), (18, 44), (29, 32)]))


@icon("model/weld_groove_k")
def i_groove_k(ic):
    _groove(ic, d_poly([(25, 20), (46, 20), (32, 32), (46, 44), (25, 44)]))


@icon("model/weld_groove_y")
def i_groove_y(ic):
    _groove(ic, d_poly([(18, 20), (46, 20), (35, 33), (35, 44), (29, 44), (29, 33)]))


@icon("model/weld_groove_hy")
def i_groove_hy(ic):
    _groove(ic, d_poly([(25, 20), (46, 20), (31.5, 33), (31.5, 44), (25, 44)]))


# ---- weld types: fusion welds in section ------------------------------------------------------------
@icon("model/weld_type_groove")
def i_type_groove(ic):
    ic.path("M 24 47 A 8 6 0 0 0 40 47 Z", fill=A3)
    ic.rect(4, 23, 56, 24, fill=P2)
    ic.path("M 16 23 Q 32 9 48 23 L 34.5 47 L 29.5 47 Z", fill=A2)


@icon("model/weld_type_fillet")
def i_type_fillet(ic):
    ic.rect(9, 6, 15, 38, fill=P3)
    ic.rect(6, 44, 52, 14, fill=P2)
    ic.poly((24, 18), (24, 44), (50, 44), fill=A2)


@icon("model/weld_type_groove_fillet")
def i_type_groove_fillet(ic):
    ic.rect(25, 5, 16, 39, fill=P3)
    ic.rect(5, 44, 54, 14, fill=P2)
    ic.poly((25, 28), (41, 44), (25, 44), fill=A3)
    ic.poly((25, 24), (25, 44), (7, 44), fill=A2)


@icon("model/weld_type_edge")
def i_type_edge(ic):
    ic.rect(18, 20, 14, 38, fill=P2)
    ic.rect(32, 20, 14, 38, fill=P3)
    ic.ellipse(32, 19, 15, 11, fill=A2)


@icon("model/weld_type_flanged_butt")
def i_type_flanged_butt(ic):
    ic.path("M 8 50 L 21 50 Q 27.5 50 27.5 43 L 27.5 22", stroke=P2, w=9)
    ic.path("M 56 50 L 43 50 Q 36.5 50 36.5 43 L 36.5 22", stroke=P3, w=9)
    ic.ellipse(32, 19, 11, 9, fill=A2)


@icon("model/weld_type_flanged_corner")
def i_type_flanged_corner(ic):
    ic.path("M 8 50 L 21 50 Q 27.5 50 27.5 43 L 27.5 22", stroke=P2, w=9)
    ic.rect(32, 20, 10, 38, fill=P3)
    ic.ellipse(32.5, 19, 11, 9, fill=A2)


@icon("model/weld_type_root_gap")
def i_type_root_gap(ic):
    ic.poly((4, 12), (19, 12), (27, 38), (4, 38), fill=P2)
    ic.poly((60, 12), (45, 12), (37, 38), (60, 38), fill=P2)
    ic.line((27, 43), (27, 57), c=A3, w=THIN)
    ic.line((37, 43), (37, 57), c=A3, w=THIN)
    ic.arrow((6, 50), (25, 50), head=9)
    ic.arrow((58, 50), (39, 50), head=9)


@icon("model/weld_type_overlay")
def i_type_overlay(ic):
    for x in (12, 25.3, 38.7, 52):
        ic.ellipse(x, 28, 8, 9, fill=A2)
    ic.rect(5, 26, 54, 6, fill=A2)
    ic.rect(5, 32, 54, 16, fill=P2)


@icon("model/weld_type_plug_slot")
def i_type_plug_slot(ic):
    _sheets(ic, 20, 13)
    ic.path("M 20 20 Q 32 12 44 20 L 44 33 L 20 33 Z", fill=A2)


@icon("model/weld_type_stud")
def i_type_stud(ic):
    ic.rect(5, 44, 54, 13, fill=P2)
    ic.rect(25, 5, 14, 39, 2, fill=P3)
    ic.path("M 15 44 Q 18 36 25 34 L 39 34 Q 46 36 49 44 Z", fill=A2)


@icon("model/weld_type_stake")
def i_type_stake(ic):
    ic.rect(5, 9, 54, 12, fill=P2)
    ic.rect(24, 21, 16, 36, fill=P3)
    ic.path("M 26 9 L 38 9 L 35 40 Q 32 46 29 40 Z", fill=A2)


@icon("model/weld_type_fusion_spot")
def i_type_fusion_spot(ic):
    _sheets(ic, 20, 13)
    ic.path("M 19 20 Q 32 9 45 20 L 41 32 Q 32 46 23 32 Z", fill=A2)


@icon("model/weld_type_fusion_seam")
def i_type_fusion_seam(ic):
    ic.box(5, 26, 44, 13, d=10)
    ic.rect(5, 39, 44, 13, fill=P3)
    ic.poly((49, 39), (59, 29), (59, 42), (49, 52), fill=GUIDE)
    ic.poly((20, 26), (34, 26), (44, 16), (30, 16), fill=A3)
    ic.path("M 20 26 L 34 26 L 30 44 Q 27 48 24 44 Z", fill=A2)


@icon("model/weld_type_seam_only")
def i_type_seam_only(ic):
    ic.box(5, 26, 44, 26, d=10)
    ic.line((27, 51), (27, 26), (37, 16), c=A3, w=W)


@icon("model/weld_type_bead_line")
def i_type_bead_line(ic):
    ic.slab(4, 16, 44, 34, skew=12, fill=P2)
    ic.line((14, 42), (46, 24), c=A2, w=10)
    ic.line((14, 42), (46, 24), c=A1, w=THIN, dash=(1, 7))


@icon("model/weld_type_sheet_rip")
def i_type_sheet_rip(ic):
    ic.path("M 6 56 L 6 18 Q 6 10 14 10 L 28 10 L 28 40 L 36 40 L 36 10 L 50 10 Q 58 10 58 18 L 58 56 Z", fill=P2)
    ic.rect(28, 20, 8, 20, fill=A2)
    ic.rect(28, 10, 8, 10, fill=A1)


# ---- weld types: pressure and solid-state welds -------------------------------------------------------
@icon("model/weld_type_spot")
def i_type_spot(ic):
    _sheets(ic, 22, 10)
    ic.ellipse(32, 32, 12, 6.5, fill=A2)
    ic.poly((25, 4), (39, 4), (39, 12), (36, 20), (28, 20), (25, 12), fill=A3)
    ic.poly((25, 60), (39, 60), (39, 52), (36, 44), (28, 44), (25, 52), fill=A3)


@icon("model/weld_type_projection")
def i_type_projection(ic):
    _sheets(ic, 22, 10)
    for x in (19, 45):
        ic.ellipse(x, 32, 7, 6, fill=A2)
    ic.rect(9, 8, 46, 12, 2, fill=A3)
    ic.rect(9, 44, 46, 12, 2, fill=A3)


@icon("model/weld_type_resistance_seam")
def i_type_resistance_seam(ic):
    _sheets(ic, 26, 6)
    ic.rect(9, 29, 34, 6, 3, fill=A2)
    for y in (14, 50):
        ic.circle(40, y, 10.5, fill=A3)
        ic.circle(40, y, 3.2, fill=GAP)


@icon("model/weld_type_cold_pressure")
def i_type_cold_pressure(ic):
    _sheets(ic, 23, 9)
    ic.rect(19, 29, 26, 6, 3, fill=A2)
    ic.arrow((32, 3), (32, 21), head=10, w=5)
    ic.arrow((32, 61), (32, 43), head=10, w=5)


@icon("model/weld_type_diffusion")
def i_type_diffusion(ic):
    _sheets(ic, 14, 18)
    ic.rect(5, 25, 54, 14, fill=A1)
    for i, x in enumerate((13, 25.7, 38.3, 51)):
        ic.dot(x, 29 if i % 2 == 0 else 35, 3.2, c=A3)


@icon("model/weld_type_explosion")
def i_type_explosion(ic):
    ic.poly(*star(32, 17, 15, 7, points=8), fill=A2)
    ic.rect(5, 34, 54, 11, fill=P2)
    ic.rect(5, 45, 54, 13, fill=P3)
    ic.spline((5, 45), (11.75, 42), (18.5, 45), (25.25, 48), (32, 45), (38.75, 42), (45.5, 45), (52.25, 48), (59, 45), c=A3, w=3)


@icon("model/weld_type_friction")
def i_type_friction(ic):
    ic.rect(4, 22, 28, 20, fill=P2)
    ic.rect(32, 22, 28, 20, fill=P3)
    ic.ellipse(32, 32, 5.5, 15, fill=A2)
    ic.arc_arrow(50, 32, 7, 100, -100, ry=20, gap=1.2, head=9)


@icon("model/weld_type_friction_stir")
def i_type_friction_stir(ic):
    ic.rect(5, 9, 54, 23, fill=P2)
    ic.rect(5, 32, 54, 23, fill=P3)
    trail = d_rect(5, 24, 32, 16)
    ic.path(trail, fill=A1)
    _ripples(ic, trail, (0, 10), 32, 11, A2, w=3)
    ic.circle(37, 32, 10, fill=A2)
    ic.arc_arrow(37, 32, 16, 150, -40, head=9, gap=1.2)


@icon("model/weld_type_magnetic_pulse")
def i_type_magnetic_pulse(ic):
    ic.rect(28, 31, 32, 12, fill=P3)
    ic.rect(4, 27, 36, 20, fill=P2)
    for x in (22, 33):
        ic.line((x, 19), (x, 55), c=A3, w=5, gap=1.2)
    ic.poly((49, 3), (40, 16), (46.5, 16), (43, 27), (55, 12), (48.5, 12), (53, 3), fill=A2)


@icon("model/weld_type_ultrasonic")
def i_type_ultrasonic(ic):
    _sheets(ic, 38, 8)
    ic.rect(22, 43, 20, 6, 3, fill=A2)
    ic.poly((24, 6), (40, 6), (37, 36), (27, 36), fill=A3)
    for r in (8, 15):
        ic.arc(25, 20, r, 135, 225, c=A2, w=3.2)
        ic.arc(39, 20, r, -45, 45, c=A2, w=3.2)
