"""Model icons from r to z (surface and solid features, sheet metal, status, timeline, text) and the photo-rendering workspace."""
from lib import *  # noqa: F401,F403


# ---- helpers shared by this batch -----------------------------------------------------------------
def _join(top, bottom_reversed):
    """A closed outline from two open path strings: along the first, then along the second."""
    return top + " L " + bottom_reversed[2:] + " Z"


def _pic(ic, x, y, w, h, fill=P2, hill=P3, sun=A2, r=4):
    """The render family's picture: a rounded frame with a plain landscape (two hills and a sun)."""
    ic.rect(x, y, w, h, r, fill=fill)
    with ic.clip(d_rect(x, y, w, h, r)):
        ic.poly((x, y + h), (x, y + h * 0.78), (x + w * 0.3, y + h * 0.45), (x + w * 0.5, y + h * 0.72), (x + w * 0.72, y + h * 0.38), (x + w, y + h * 0.8), (x + w, y + h), fill=hill)
    if sun:
        ic.circle(x + w * 0.28, y + h * 0.25, max(3.2, h * 0.1), fill=sun)


def _ball(ic, cx, cy, r, fill=A2, hi=A1):
    """The render family's look sample: a ball with a highlight."""
    ic.circle(cx, cy, r, fill=fill)
    if hi and r >= 10:
        ic.circle(cx - r * 0.36, cy - r * 0.36, r * 0.24, fill=hi)


def _camera(ic, cx, cy, s=1.0, body=P2, top=P3, lens=A2):
    """The render family's shot: a camera seen from the front."""
    ic.rect(cx - 12 * s, cy - 21 * s, 24 * s, 12 * s, 3, fill=top)
    ic.rect(cx - 26 * s, cy - 13 * s, 52 * s, 34 * s, 5, fill=body)
    ic.circle(cx, cy + 4 * s, 12.5 * s, fill=P1)
    ic.circle(cx, cy + 4 * s, 8.5 * s, fill=lens)


def _rays(ic, cx, cy, r0, r1, angles, c=A3, w=W):
    for a in angles:
        ic.line(pol(cx, cy, r0, a), pol(cx, cy, r1, a), c=c, w=w)


def _bulb(ic, cx, cy, r, glass=A2, base=P3):
    """The render family's lamp: a round bulb on a screw base."""
    ic.rect(cx - r * 0.55, cy + r * 0.6, r * 1.1, r * 1.05, 2.5, fill=base)
    ic.circle(cx, cy, r, fill=glass)


# ---- joints and motion --------------------------------------------------------------------------------
@icon("model/rack_pinion")
def i_rack_pinion(ic):
    ic.gear(32, 23, 19, teeth=8, depth=5, fill=P2)
    d = "M 4 58 L 4 49"
    for x in (7, 19, 31, 43):
        d += f" L {x} 49 L {x + 1} 43 L {x + 6} 43 L {x + 7} 49"
    d += " L 60 49 L 60 58 Z"
    ic.path(d, fill=A2)


@icon("model/reach")
def i_reach(ic):
    ic.rect(5, 50, 24, 8, 2, fill=P3)
    ic.line((17, 50), (24, 24), c=P2, w=8)
    ic.line((24, 24), (44, 19), c=P2, w=8)
    ic.dot(24, 24, 2.6, c=INK)
    ic.ring(51, 14, 6.5, c=A3, w=3.4, gap=1.2)
    ic.dot(51, 14, 2.6)


@icon("model/screw")
def i_screw(ic):
    ic.rect(13, 5, 30, 12, 3, fill=P3)
    ic.rect(21, 17, 14, 41, 0, fill=P2)
    with ic.clip(d_rect(21, 17, 14, 41)):
        for y in (24, 52):
            ic.line((20, y + 3), (36, y - 3), c=INK, w=2.2)
    ic.rect(10, 31, 36, 13, 3, fill=A2)
    ic.arrow((55, 20), (55, 56), both=True, head=8)


@icon("model/rigid_group")
def i_rigid_group(ic):
    ic.rect(5, 6, 26, 26, 3, fill=P2)
    ic.rect(33, 32, 26, 26, 3, fill=P3)
    ic.line((18, 19), (46, 45), c=A3, w=5, gap=1.2)
    ic.dot(18, 19, 5.5, gap=1.2)
    ic.dot(46, 45, 5.5, gap=1.2)


@icon("model/revert")
def i_revert(ic):
    ic.rect(5, 28, 22, 26, 3, fill=A2)
    ic.rect(38, 29, 20, 24, 3, stroke=GUIDE, sw=THIN, dash=(4, 4.5))
    ic.arc_arrow(32, 28, 17, 25, 150, ry=16, gap=1.2)


@icon("model/trace")
def i_trace(ic):
    ic.spline((9, 52), (18, 28), (34, 40), (50, 16), c=A3, w=W)
    ic.dot(9, 52, 4)
    ic.circle(50, 16, 10.2, fill=GAP)
    ic.circle(50, 16, 9, fill=P3)


@icon("model/rotate_member")
def i_rotate_member(ic):
    ic.poly((14, 12), (23, 12), (23, 43), (46, 43), (46, 52), (14, 52), fill=P2)
    ic.arc_arrow(26, 40, 28, 78, 8, gap=1.2)


# ---- sheet metal --------------------------------------------------------------------------------------
@icon("model/unfold")
def i_unfold(ic):
    ic.rect(4, 42, 28, 11, 0, fill=P2)
    ic.rect(32, 42, 28, 11, 0, fill=A2)
    ic.dashed((27, 37), (27, 9))
    ic.arc_arrow(32, 42, 25, 72, 20, head=9)


@icon("model/refold")
def i_refold(ic):
    ic.rect(4, 42, 28, 11, 0, fill=P2)
    ic.rect(21, 8, 11, 34, 0, fill=A2)
    ic.dashed((38, 48), (60, 48))
    ic.arc_arrow(32, 42, 25, 14, 66, head=9)


@icon("model/sheet")
def i_sheet(ic):
    ic.poly((20, 40), (58, 40), (42, 57), (4, 57), fill=P2)
    ic.rect(20, 8, 38, 32, 0, fill=A2)
    ic.line((20, 40), (58, 40), c=A3, w=THIN)


@icon("model/sheet_rules")
def i_sheet_rules(ic):
    ic.sheet(11, 5, 42, 54)
    ic.line((21, 15), (21, 30), (37, 30), c=A3, w=5)
    ic.line((21, 41), (43, 41), c=INK, w=3)
    ic.line((21, 50), (43, 50), c=INK, w=3)


@icon("model/sheet_tab")
def i_sheet_tab(ic):
    ic.rect(5, 28, 54, 28, 0, fill=P2)
    ic.path("M 21 28 L 21 12 A 4 4 0 0 1 25 8 L 39 8 A 4 4 0 0 1 43 12 L 43 28 Z", fill=A2)


# ---- solid features -----------------------------------------------------------------------------------
@icon("model/replace_face")
def i_replace_face(ic):
    ic.poly((44, 32), (54, 22), (54, 46), (44, 56), fill=P3)
    ic.path("M 8 32 Q 26 14 44 32 L 44 56 L 8 56 Z", fill=P2)
    ic.path("M 8 32 Q 26 14 44 32 L 54 22 Q 36 4 18 22 Z", fill=A2)
    ic.path("M 8 32 Q 26 14 44 32", stroke=A3, w=THIN)


@icon("model/rest")
def i_rest(ic):
    ic.poly((6, 8), (15, 8), (15, 47), (49, 47), (49, 8), (58, 8), (58, 56), (6, 56), fill=P2)
    ic.rect(15, 28, 18, 19, 0, fill=A2)
    ic.line((15, 28), (33, 28), c=A3, w=THIN)


@icon("model/rib")
def i_rib(ic):
    ic.poly((6, 6), (17, 6), (17, 46), (58, 46), (58, 57), (6, 57), fill=P2)
    ic.poly((17, 14), (17, 46), (50, 46), fill=A2)


@icon("model/web")
def i_web(ic):
    ic.path(d_rect(5, 7, 54, 50, 4) + " " + d_rect(13, 15, 38, 34, 0), fill=P2, evenodd=True)
    ic.line((32, 15), (32, 49), c=A2, w=6)
    ic.line((13, 32), (51, 32), c=A2, w=6)


@icon("model/wedge")
def i_wedge(ic):
    ic.poly((7, 22), (19, 10), (57, 44), (45, 56), fill=A1)
    ic.poly((7, 56), (45, 56), (7, 22), fill=A2)


@icon("model/scale")
def i_scale(ic):
    ic.rect(6, 6, 52, 52, 4, fill=A1, stroke=A3, sw=THIN)
    ic.rect(6, 34, 24, 24, 3, fill=P2)
    ic.arrow((30, 34), (51, 13), gap=1.2)


@icon("model/section")
def i_section(ic):
    ic.path(d_poly([(38, 20), (55, 3), (55, 44), (38, 61)]), fill=A1, stroke=A3, w=THIN)
    ic.box(4, 29, 34, 24, d=10, side=A2)


@icon("model/shaft_spline")
def i_shaft_spline(ic):
    for k in (10, 8, 6, 4, 2):
        ic.path(d_poly(gear_pts(27 + k, 37 - k, 21, teeth=8, depth=5)), fill=P3)
    ic.path(d_poly(gear_pts(27, 37, 21, teeth=8, depth=5)), fill=A2)


@icon("model/snap_fit")
def i_snap_fit(ic):
    ic.rect(5, 48, 54, 10, 0, fill=P2)
    ic.rect(49, 24, 10, 24, 0, fill=P2)
    ic.rect(36, 24, 13, 9, 0, fill=P3)
    ic.poly((20, 48), (20, 6), (29, 6), (42, 21), (29, 21), (29, 48), fill=A2)


@icon("model/split_body")
def i_split_body(ic):
    ic.box(33, 26, 18, 28, d=9, front=A2, top=A1, side=A3)
    ic.box(4, 26, 18, 28, d=9)


@icon("model/split_face")
def i_split_face(ic):
    ic.box(7, 24, 38, 32, d=11)
    ic.poly((29, 24), (22, 40), (31, 56), (45, 56), (45, 24), fill=A1)
    ic.line((29, 24), (22, 40), (31, 56), c=A3, w=3.4)


@icon("model/thread")
def i_thread(ic):
    ic.cyl(32, 10, 16, 44)
    with ic.clip("M 16 10 L 16 54 A 16 5.76 0 0 0 48 54 L 48 10 Z"):
        for y in (22, 33, 44):
            ic.line((14, y - 3), (50, y + 9), c=A3, w=3.6)
    ic.ellipse(32, 10, 16, 5.76, fill=P1)


@icon("model/silhouette")
def i_silhouette(ic):
    ic.box(9, 25, 32, 30, d=14)
    ic.line((9, 25), (23, 11), (55, 11), (55, 41), (41, 55), (9, 55), c=A3, w=W, close=True)


@icon("model/zebra")
def i_zebra(ic):
    ic.circle(32, 32, 26, fill=A1)
    with ic.clip(d_ellipse(32, 32, 26, 26)):
        for x in (12, 27, 42, 54):
            ic.spline((x - 4, 8), (x + 4, 24), (x - 4, 40), (x + 2, 56), c=A3, w=6.5)


# ---- surfaces -----------------------------------------------------------------------------------------
_SURF_TOP = [(15, 14), (30, 8), (44, 17), (59, 10)]
_SURF_BOT = [(5, 50), (20, 44), (34, 54), (49, 47)]


@icon("model/surface")
def i_surface(ic):
    ic.path(_join(d_spline(_SURF_TOP), d_spline(_SURF_BOT[::-1])), fill=A1, stroke=A3, w=3.2)


@icon("model/ruled")
def i_ruled(ic):
    top = [(6, 17), (22, 8), (40, 19), (58, 9)]
    bot = [(6, 49), (24, 56), (42, 46), (58, 53)]
    ic.path(_join(d_spline(top), d_spline(bot[::-1])), fill=A1)
    for p, q in zip(top, bot):
        ic.line(p, q, c=A2, w=2.2)
    ic.spline(*top, c=A3, w=W)
    ic.spline(*bot, c=A3, w=W)


@icon("model/thicken")
def i_thicken(ic):
    low = [(6, 50), (22, 40), (42, 46), (58, 34)]
    high = [(x, y - 15) for x, y in low]
    ic.path(_join(d_spline(high), d_spline(low[::-1])), fill=A1)
    ic.spline(*low, c=A3, w=W)
    ic.arrow((31, 37), (31, 6), gap=1.2)


@icon("model/reverse_normal")
def i_reverse_normal(ic):
    ic.dashed((32, 22), (32, 5))
    ic.slab(4, 20, 46, 22, skew=10)
    ic.arrow((32, 31), (32, 60), gap=1.2)
    ic.dot(32, 31, 3.2, gap=1.2)


@icon("model/stitch")
def i_stitch(ic):
    ic.rect(5, 8, 27, 48, 3, fill=P2)
    ic.rect(32, 8, 27, 48, 3, fill=P3)
    for y in (16, 27, 38, 49):
        ic.line((25, y), (39, y - 3), c=A3, w=4, gap=1)


@icon("model/unstitch")
def i_unstitch(ic):
    ic.rect(4, 8, 22, 48, 3, fill=P2)
    ic.rect(38, 8, 22, 48, 3, fill=P3)
    ic.arrow((32, 22), (10, 22), gap=1.2, head=8)
    ic.arrow((32, 42), (54, 42), gap=1.2, head=8)


@icon("model/untrim")
def i_untrim(ic):
    ic.slab(4, 13, 46, 38, skew=10)
    ic.ellipse(32, 32, 13, 9, fill=A1, stroke=A3, w=THIN, dash=(4, 4))


# ---- browser, lists and utilities ---------------------------------------------------------------------
@icon("model/rename")
def i_rename(ic):
    ic.rect(4, 17, 56, 30, 5, fill=P2)
    ic.text("A", 12, 24, size=16, c=INK, w=3.4)
    ic.line((41, 9), (41, 55), c=A3, w=3.6, gap=1.2)
    ic.line((35, 8), (47, 8), c=A3, w=3.6)
    ic.line((35, 56), (47, 56), c=A3, w=3.6)


@icon("model/reorder")
def i_reorder(ic):
    ic.rect(5, 7, 36, 13, 3, fill=P2)
    ic.rect(5, 25.5, 36, 13, 3, fill=A2)
    ic.rect(5, 44, 36, 13, 3, fill=P2)
    ic.arrow((51, 6), (51, 58), both=True)


@icon("model/restore")
def i_restore(ic):
    ic.arc_arrow(32, 32, 23, -165, 140, head=10)
    ic.line((32, 19), (32, 33), (41, 39), c=LINE, w=W)


@icon("model/update")
def i_update(ic):
    ic.arc_arrow(32, 32, 22, 170, 28, head=10, w=5)
    ic.arc_arrow(32, 32, 22, -10, -152, head=10, w=5)


@icon("model/select")
def i_select(ic):
    ic.rect(5, 5, 42, 40, 4, fill=A1, stroke=A3, sw=THIN, dash=(5, 4.5))
    pts = [(27, 22), (27, 54), (35, 47), (40.5, 59.5), (46.5, 57), (41, 45), (52, 45)]
    ic.path(d_poly(pts), fill=GAP, stroke=GAP, w=4.4)
    ic.path(d_poly(pts), fill=A3, stroke=A3, w=1.6)


@icon("model/star")
def i_star(ic):
    ic.path(d_poly(star(32, 34.5, 27, 12)), fill=A2, stroke=A2, w=3)


@icon("model/text")
def i_text(ic):
    ic.line((11, 12), (53, 12), c=A3, w=7.5)
    ic.line((32, 12), (32, 53), c=A3, w=7.5)
    ic.line((24, 54), (40, 54), c=A3, w=5)


# ---- status -------------------------------------------------------------------------------------------
@icon("model/status_error")
def i_status_error(ic):
    ic.circle(32, 32, 27, fill=A3)
    ic.cross(32, 32, 9.5, c=GAP, w=5.5)


@icon("model/status_warning")
def i_status_warning(ic):
    ic.path(d_poly([(32, 9), (56, 52), (8, 52)]), fill=A2, stroke=A2, w=7)
    ic.line((32, 23), (32, 37), c=GAP, w=5.5)
    ic.circle(32, 47, 3.3, fill=GAP)


@icon("model/status_recovery")
def i_status_recovery(ic):
    ic.sheet(11, 4, 42, 56)
    ic.arc_arrow(32, 36, 12, -160, 130, head=8, w=3.8)


# ---- timeline -----------------------------------------------------------------------------------------
@icon("model/rollback")
def i_rollback(ic):
    ic.rect(4, 38, 13, 16, 2.5, fill=P2)
    ic.rect(20, 38, 13, 16, 2.5, fill=P2)
    ic.rect(46, 39.3, 12, 13.4, 2.5, stroke=GUIDE, sw=THIN, dash=(4, 4))
    ic.line((39, 30), (39, 59), c=A3, w=W)
    ic.poly((32, 22), (46, 22), (39, 32), fill=A3, stroke=A3, w=2)
    ic.arrow((59, 10), (30, 10), head=9)


@icon("model/timeline_1d")
def i_timeline_1d(ic):
    ic.line((4, 32), (60, 32), c=LINE, w=THIN)
    for x, tone in ((5, P2), (25, A2), (45, P2)):
        ic.rect(x, 24, 14, 16, 3, fill=tone)


@icon("model/timeline_2d")
def i_timeline_2d(ic):
    for y, tones in ((10, (P2, A2, P2)), (38, (P2, P2))):
        ic.line((4, y + 8), (60 if len(tones) == 3 else 40, y + 8), c=LINE, w=THIN)
        for x, tone in zip((5, 25, 45), tones):
            ic.rect(x, y, 14, 16, 3, fill=tone)


@icon("model/timeline_play")
def i_timeline_play(ic):
    ic.path(d_poly([(20, 8), (20, 38), (47, 23)]), fill=A2, stroke=A2, w=5)
    for x in (6, 25, 44):
        ic.rect(x, 48, 14, 10, 2.5, fill=P2)


@icon("model/timeline_stop")
def i_timeline_stop(ic):
    ic.rect(16, 5, 32, 34, 5, fill=A2)
    for x in (6, 25, 44):
        ic.rect(x, 48, 14, 10, 2.5, fill=P2)


# =========================================================================================================
# The photo-rendering workspace. Shared vocabulary: a picture frame (images and output), a ball
# (looks and materials), a camera (shots), a sun or bulb with rays (lights).
# =========================================================================================================

# ---- pictures and output ------------------------------------------------------------------------------
@icon("model/render_image")
def i_render_image(ic):
    _pic(ic, 5, 10, 54, 44)


@icon("model/render_execute")
def i_render_execute(ic):
    ic.rect(5, 10, 54, 44, 5, fill=P2)
    ic.path(d_poly([(25, 21), (25, 43), (44, 32)]), fill=A3, stroke=A3, w=4)


@icon("model/render_cancel")
def i_render_cancel(ic):
    _pic(ic, 4, 7, 50, 40, sun=None)
    ic.badge(48, 47, "cross", r=11)


@icon("model/render_check")
def i_render_check(ic):
    _pic(ic, 4, 7, 50, 40, sun=None)
    ic.badge(48, 47, "check", r=11)


@icon("model/render_results")
def i_render_results(ic):
    ic.rect(16, 6, 43, 34, 4, fill=P3)
    ic.rect(3.5, 16.5, 47, 41, 5, fill=GAP)
    _pic(ic, 5, 18, 44, 38, hill=A2, sun=A3)


@icon("model/render_all_shots")
def i_render_all_shots(ic):
    ic.rect(22, 5, 37, 28, 4, fill=P3)
    ic.rect(12, 13, 40, 31, 4.5, fill=GAP)
    ic.rect(14, 15, 37, 28, 4, fill=P2)
    ic.rect(3, 23, 41, 35, 4.5, fill=GAP)
    ic.rect(5, 25, 38, 32, 4, fill=A2)
    ic.path(d_poly([(19, 34), (19, 48), (31, 41)]), fill=GAP, stroke=GAP, w=3)


@icon("model/render_export_image")
def i_render_export_image(ic):
    _pic(ic, 4, 18, 44, 40, sun=None)
    ic.arrow((30, 34), (58, 6), gap=1.6, head=11, w=5)


@icon("model/render_compare")
def i_render_compare(ic):
    with ic.clip(d_rect(4, 11, 56, 42, 5)):
        ic.rect(4, 11, 28, 42, 0, fill=P2)
        ic.rect(32, 11, 28, 42, 0, fill=A1)
        ic.poly((4, 53), (4, 46), (19, 30), (30, 42), (32, 39.7), (32, 53), fill=P3)
        ic.poly((32, 53), (32, 39.7), (44, 26), (60, 46), (60, 53), fill=A2)
    ic.line((32, 5), (32, 59), c=LINE, w=3.4, gap=1.2)
    ic.dot(32, 32, 5.5, c=LINE, gap=1.2)


@icon("model/render_aspect_frame")
def i_render_aspect_frame(ic):
    ic.rect(4, 14, 56, 36, 4, fill=P2)
    ic.rect(15, 7, 34, 50, 2, fill=GAP)
    ic.rect(16.5, 8.5, 31, 47, 2, fill=A1, stroke=A3, sw=3.4)


@icon("model/render_frame_guides")
def i_render_frame_guides(ic):
    ic.rect(4, 10, 56, 44, 4, fill=P2)
    for x in (22.7, 41.3):
        ic.line((x, 12), (x, 52), c=A3, w=THIN)
    for y in (24.7, 39.3):
        ic.line((6, y), (58, y), c=A3, w=THIN)


@icon("model/render_output_size")
def i_render_output_size(ic):
    _pic(ic, 4, 4, 42, 36, sun=None)
    ic.arrow((4, 52), (46, 52), both=True, head=8)
    ic.arrow((55, 4), (55, 40), both=True, head=8)


@icon("model/render_fit_product")
def i_render_fit_product(ic):
    ic.box(19, 27, 20, 20, d=7)
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        cx, cy = 32 - 26 * sx, 32 - 26 * sy
        ic.line((cx + 13 * sx, cy), (cx, cy), (cx, cy + 13 * sy), c=A3, w=W)


@icon("model/render_quality")
def i_render_quality(ic):
    ic.poly((32, 7), (24, 7), (24, 15), (16, 15), (16, 23), (8, 23), (8, 41), (16, 41), (16, 49), (24, 49), (24, 57), (32, 57), fill=P2)
    ic.sector(32, 32, 25, -90, 90, fill=A2)
    ic.line((32, 4), (32, 60), c=GAP, w=2.4)


@icon("model/render_transparent_background")
def i_render_transparent_background(ic):
    with ic.clip(d_rect(5, 5, 54, 54, 5)):
        ic.rect(5, 5, 54, 54, 0, fill=P1)
        for i in range(4):
            for j in range(4):
                if (i + j) % 2 == 0:
                    ic.rect(5 + i * 13.5, 5 + j * 13.5, 13.5, 13.5, 0, fill=P3)
    ic.circle(32, 32, 18.6, fill=GAP)
    _ball(ic, 32, 32, 17)


# ---- looks and materials ------------------------------------------------------------------------------
@icon("model/render_appearance")
def i_render_appearance(ic):
    ic.ellipse(32, 55, 20, 4.5, fill=P3)
    _ball(ic, 32, 29, 24)


@icon("model/render_library")
def i_render_library(ic):
    for (x, y), tone in zip(((18, 18), (46, 18), (18, 46), (46, 46)), (A2, P3, P2, A3)):
        ic.circle(x, y, 12.5, fill=tone)


@icon("model/render_copy_look")
def i_render_copy_look(ic):
    _ball(ic, 15, 42, 11)
    ic.circle(48, 42, 9.6, fill=A1, stroke=A3, w=THIN, dash=(4, 4))
    ic.arc_arrow(31.5, 34, 20, 145, 38, head=9)


@icon("model/render_same_look")
def i_render_same_look(ic):
    _ball(ic, 15, 32, 11)
    _ball(ic, 49, 32, 11)
    ic.line((28.5, 28), (35.5, 28), c=LINE, w=3.6)
    ic.line((28.5, 36), (35.5, 36), c=LINE, w=3.6)


@icon("model/render_from_material")
def i_render_from_material(ic):
    ic.box(4, 30, 16, 18, d=6)
    ic.arrow((27, 36), (39, 36), head=8)
    _ball(ic, 50, 36, 10.5)


@icon("model/render_replace_all")
def i_render_replace_all(ic):
    ic.arc_arrow(32, 18, 11, 165, 25, head=7.5, w=3.8)
    ic.arc_arrow(32, 18, 11, -15, -155, head=7.5, w=3.8)
    for x in (13, 32, 51):
        ic.circle(x, 48, 9, fill=A2)


@icon("model/render_paint")
def i_render_paint(ic):
    ic.spline((7, 50), (18, 57), (30, 51), (42, 56), c=A1, w=8)
    ic.line((54, 9), (36, 27), c=P3, w=7)
    ic.line((33, 30), (30, 33), c=P2, w=10)
    ic.path("M 31 28 L 37 34 Q 32 48 17 48 Q 24 40 31 28 Z", fill=A2, stroke=A2, w=2)


@icon("model/render_pick_up")
def i_render_pick_up(ic):
    ic.line((38, 26), (19, 45), c=P2, w=8)
    ic.line((19, 45), (13, 51), c=A3, w=4.4)
    ic.line((33, 17), (47, 31), c=P3, w=6)
    ic.line((42, 22), (50, 14), c=P3, w=11)
    ic.circle(8.5, 55.5, 4, fill=A2)


# ---- shots --------------------------------------------------------------------------------------------
@icon("model/render_shot")
def i_render_shot(ic):
    _camera(ic, 32, 32, 1.06)


@icon("model/render_update_shot")
def i_render_update_shot(ic):
    _camera(ic, 27, 27, 0.86)
    ic.circle(47, 47, 15, fill=GAP)
    ic.arc_arrow(47, 47, 9.5, 70, -215, head=8, w=3.8)


@icon("model/render_shots_strip")
def i_render_shots_strip(ic):
    ic.rect(3, 8, 58, 48, 3, fill=P3)
    for x in (8, 21.5, 35, 48.5):
        ic.rect(x, 12, 7, 5.5, 1.5, fill=GAP)
        ic.rect(x, 46.5, 7, 5.5, 1.5, fill=GAP)
    for x, tone in ((7, P1), (25, A2), (43, P1)):
        ic.rect(x, 22, 14, 20, 2, fill=tone)


@icon("model/render_lens")
def i_render_lens(ic):
    ic.circle(32, 32, 27, fill=P3)
    ic.circle(32, 32, 20.5, fill=P1)
    ic.circle(32, 32, 14.5, fill=A2)
    ic.circle(27, 27, 4, fill=A1)


# ---- scene, environment and lights --------------------------------------------------------------------
@icon("model/render_scene")
def i_render_scene(ic):
    ic.box(6, 36, 26, 20, d=9)
    ic.circle(46, 17, 7, fill=A2)
    _rays(ic, 46, 17, 11, 14.5, range(0, 360, 60), w=3.4)


@icon("model/render_environment")
def i_render_environment(ic):
    ic.sector(32, 44, 26, 0, 180, fill=A1)
    ic.ellipse(32, 44, 26, 9, fill=P2)
    ic.arc(32, 44, 26, 0, 180, c=A3, w=W)
    ic.circle(32, 39, 7, fill=P3)
    x, y = pol(32, 44, 26, 52)
    ic.dot(x, y, 5.5, gap=1.4)


@icon("model/render_backdrop")
def i_render_backdrop(ic):
    ic.path("M 6 9 A 4 4 0 0 1 10 5 L 54 5 A 4 4 0 0 1 58 9 L 58 40 L 6 40 Z", fill=A1)
    ic.path("M 6 36 Q 32 48 58 36 L 58 55 A 4 4 0 0 1 54 59 L 10 59 A 4 4 0 0 1 6 55 Z", fill=A2)
    ic.circle(32, 36, 12, fill=P2)


@icon("model/render_ground")
def i_render_ground(ic):
    ic.plane(4, 38, 44, 19, skew=12)
    ic.circle(32, 28, 16.5, fill=GAP)
    ic.circle(32, 28, 15, fill=P2)
    ic.circle(26.5, 22.5, 3.6, fill=P1)


@icon("model/render_sun")
def i_render_sun(ic):
    ic.circle(32, 32, 12.5, fill=A2)
    _rays(ic, 32, 32, 19, 26, range(0, 360, 45))


@icon("model/render_light_point")
def i_render_light_point(ic):
    _bulb(ic, 32, 33, 13)
    _rays(ic, 32, 33, 19, 26, (0, 45, 90, 135, 180))


@icon("model/render_solo_light")
def i_render_solo_light(ic):
    _bulb(ic, 10, 40, 6.5, glass=P2)
    _bulb(ic, 54, 40, 6.5, glass=P2)
    _bulb(ic, 32, 32, 11)
    _rays(ic, 32, 32, 16.5, 23, (40, 90, 140))


@icon("model/render_light_spot")
def i_render_light_spot(ic):
    ic.poly((27, 17), (60, 33), (33, 60), (17, 27), fill=A1)
    ic.ellipse(46.5, 46.5, 19, 6, rot=45, fill=A2)
    ic.path(d_poly([(13, 5), (31, 13), (13, 31), (5, 13)]), fill=P3, stroke=P3, w=3)


@icon("model/render_light_area")
def i_render_light_area(ic):
    ic.rect(6, 7, 52, 9, 2.5, fill=P3)
    ic.rect(10, 16, 44, 7, 0, fill=A2)
    for x0, x1 in ((14, 9), (26, 24), (38, 40), (50, 55)):
        ic.line((x0, 31), (x1, 55), c=A3, w=W)


@icon("model/render_light_by_highlight")
def i_render_light_by_highlight(ic):
    ic.circle(24, 40, 20, fill=P2)
    ic.circle(31, 32, 6.5, fill=A1)
    ic.circle(49, 14, 6, fill=A2)
    _rays(ic, 49, 14, 9.5, 11.5, (0, 90, 180, 270), w=3)
    ic.arrow((44, 19), (33.5, 29.5), head=7, w=3.2, gap=1)


@icon("model/render_lighting_presets")
def i_render_lighting_presets(ic):
    ic.circle(19, 32, 8, fill=A2)
    _rays(ic, 19, 32, 12, 15, range(0, 360, 45), w=3.2)
    ic.line((43, 16), (58, 16), c=A3, w=5)
    ic.line((43, 32), (58, 32), c=LINE, w=5)
    ic.line((43, 48), (58, 48), c=LINE, w=5)


@icon("model/render_exposure")
def i_render_exposure(ic):
    with ic.clip(d_rect(6, 6, 52, 52, 8)):
        ic.rect(6, 6, 52, 52, 0, fill=A1)
        ic.poly((6, 6), (58, 6), (6, 58), fill=A2)
    ic.plus(21, 21, 6, c=GAP, w=3.6)
    ic.line((37, 44), (49, 44), c=A3, w=3.6)
