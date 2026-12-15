"""The single-colour toolbar and navigation glyphs (`flat/`), the `small/` variants and three workspace marks."""
from lib import *  # noqa: F401,F403


# ---- helpers of this file ---------------------------------------------------------------------------
def _arr(ic, p0, p1, head=11, both=False, gap=0, w=NAV):
    """A one-colour arrow."""
    return ic.arrow(p0, p1, c=LINE, w=w, head=head, both=both, gap=gap)


def _d_sparkle(cx, cy, r, k=0.14):
    """A four-pointed spark with hollowed sides."""
    q = r * k
    return (
        f"M {n(cx)} {n(cy - r)} Q {n(cx + q)} {n(cy - q)} {n(cx + r)} {n(cy)} Q {n(cx + q)} {n(cy + q)} {n(cx)} {n(cy + r)} "
        f"Q {n(cx - q)} {n(cy + q)} {n(cx - r)} {n(cy)} Q {n(cx - q)} {n(cy - q)} {n(cx)} {n(cy - r)} Z"
    )


def _sparkle(ic, cx, cy, r, c=LINE):
    return ic.path(_d_sparkle(cx, cy, r), fill=c, stroke=c, w=2)


def _capsule(ic, p, q, outer=20, ring=5, gap=0):
    """The outline of a rounded bar from p to q, `outer` wide overall."""
    if gap:
        ic.line(p, q, c=GAP, w=outer + 2 * gap)
    ic.line(p, q, c=LINE, w=outer)
    return ic.line(p, q, c=GAP, w=outer - 2 * ring)


_BUBBLE = "M 16 7 L 48 7 A 10 10 0 0 1 58 17 L 58 33 A 10 10 0 0 1 48 43 L 31 43 L 16 57 L 18 43 L 16 43 A 10 10 0 0 1 6 33 L 6 17 A 10 10 0 0 1 16 7 Z"


def _frame(ic, x=6, y=10, w=52, h=44, r=5):
    return ic.rect(x, y, w, h, r, stroke=LINE, sw=NAV)


def _monitor(ic):
    ic.rect(6, 8, 52, 36, 4, stroke=LINE, sw=NAV)
    ic.line((32, 45), (32, 55), c=LINE, w=NAV)
    return ic.line((20, 56), (44, 56), c=LINE, w=NAV)


_CUBE_OUT = [(8, 22), (22, 8), (56, 8), (56, 42), (42, 56), (8, 56)]


def _cube_edges(ic, w=3.6):
    ic.path(d_poly(_CUBE_OUT), stroke=LINE, w=w)
    return ic.line((8, 22), (42, 22), (42, 56), c=LINE, w=w).line((42, 22), (56, 8), c=LINE, w=w)


def _cursor(ic, x=35, y=32):
    """A pointer whose tip is at (x, y), with a cleared band round it."""
    pts = [(x, y), (x, y + 25), (x + 6.5, y + 18.5), (x + 11.5, y + 28), (x + 16.5, y + 25.5), (x + 11.5, y + 16.5), (x + 20, y + 16)]
    ic.path(d_poly(pts), fill=GAP, stroke=GAP, w=6.5)
    return ic.path(d_poly(pts), fill=LINE, stroke=LINE, w=2)


def _blocks(ic, dy, filled):
    """Three blocks in a pile: top, bottom left, bottom right; each filled or an outline."""
    for (x, y), full in zip(((22, 4), (8, 24), (36, 24)), filled):
        if full:
            ic.rect(x, y + dy, 20, 16, 2, fill=LINE)
        else:
            ic.rect(x + 2, y + dy + 2, 16, 12, 1, stroke=LINE, sw=4)
    return ic


# ---- assistant, links, people -----------------------------------------------------------------------
@icon("flat/agent_link")
def i_agent_link(ic):
    ic.line((30, 30), (50, 50), c=LINE, w=NAV)
    _sparkle(ic, 23, 23, 19)
    ic.circle(50, 50, 8, fill=LINE)


@icon("flat/assistant")
def i_assistant(ic):
    _sparkle(ic, 26, 37, 21)
    _sparkle(ic, 49, 15, 10)


@icon("flat/prefs_assistant")
def i_prefs_assistant(ic):
    ic.path(_BUBBLE, stroke=LINE, w=NAV)
    _sparkle(ic, 32, 25, 12)


@icon("flat/discord")
def i_discord(ic):
    ic.path(_BUBBLE, stroke=LINE, w=NAV)
    for x in (20, 32, 44):
        ic.circle(x, 25, 3.6, fill=LINE)


@icon("flat/review_mark")
def i_review_mark(ic):
    ic.path(_BUBBLE, stroke=LINE, w=NAV)
    ic.check(32, 25, 10, c=LINE, w=NAV)


@icon("flat/kofi")
def i_kofi(ic):
    ic.path("M 32 56 C 2 36 6 6 32 20 C 58 6 62 36 32 56 Z", fill=LINE, stroke=LINE, w=3)


@icon("flat/briefcase")
def i_briefcase(ic):
    ic.rect(6, 20, 52, 35, 5, stroke=LINE, sw=NAV)
    ic.line((22, 19), (22, 9), (42, 9), (42, 19), c=LINE, w=NAV)
    ic.line((8, 35), (56, 35), c=LINE, w=4)


@icon("flat/bug_report")
def i_bug_report(ic):
    for y0, y1 in ((30, 22), (39, 39), (48, 56)):
        ic.line((20, y0), (6, y1), c=LINE, w=4.4)
        ic.line((44, y0), (58, y1), c=LINE, w=4.4)
    ic.ellipse(32, 39, 14, 18, fill=LINE)
    ic.circle(32, 14, 9, fill=LINE)
    ic.line((16, 23), (48, 23), c=GAP, w=3)
    ic.line((32, 30), (32, 52), c=GAP, w=3)


@icon("flat/settings_profile")
def i_settings_profile(ic):
    ic.circle(32, 19, 11.5, stroke=LINE, w=NAV)
    ic.path("M 9 57 A 23 21 0 0 1 55 57", stroke=LINE, w=NAV)


@icon("flat/shield")
def i_shield(ic):
    ic.path("M 32 5 L 54 13 L 54 30 C 54 44 44 54 32 59 C 20 54 10 44 10 30 L 10 13 Z", stroke=LINE, w=NAV)
    ic.check(32, 31, 10, c=LINE, w=NAV)


# ---- arrows and marks -------------------------------------------------------------------------------
@icon("flat/chevron")
def i_chevron(ic):
    ic.line((11, 21), (32, 42), (53, 21), c=LINE, w=6.5)


@icon("flat/chevron_right")
def i_chevron_right(ic):
    ic.line((21, 11), (42, 32), (21, 53), c=LINE, w=6.5)


@icon("flat/disclosure_closed")
def i_disclosure_closed(ic):
    ic.path(d_poly([(20, 11), (47, 32), (20, 53)]), fill=LINE, stroke=LINE, w=5)


@icon("flat/disclosure_open")
def i_disclosure_open(ic):
    ic.path(d_poly([(11, 20), (53, 20), (32, 47)]), fill=LINE, stroke=LINE, w=5)


@icon("flat/plus")
def i_plus(ic):
    ic.plus(32, 32, 22, c=LINE, w=6.5)


@icon("flat/stop")
def i_stop(ic):
    ic.rect(12, 12, 40, 40, 6, fill=LINE)


@icon("flat/send")
def i_send(ic):
    ic.path(d_poly([(5, 28), (59, 5), (37, 59), (27, 37)]), fill=LINE, stroke=LINE, w=3)
    ic.line((27, 37), (48, 16), c=GAP, w=3.4)


@icon("flat/reload")
def i_reload(ic):
    ic.arc_arrow(32, 32, 22, 40, -255, c=LINE, w=NAV, head=14)


@icon("flat/reset")
def i_reset(ic):
    ic.arc_arrow(32, 32, 22, 140, 435, c=LINE, w=NAV, head=14)


@icon("flat/export_tray")
def i_export_tray(ic):
    ic.line((8, 38), (8, 55), (56, 55), (56, 38), c=LINE, w=NAV)
    _arr(ic, (32, 43), (32, 5), head=13)


@icon("flat/import_tray")
def i_import_tray(ic):
    ic.line((8, 38), (8, 55), (56, 55), (56, 38), c=LINE, w=NAV)
    _arr(ic, (32, 6), (32, 44), head=13)


@icon("flat/status_pin")
def i_status_pin(ic):
    ic.line((32, 38), (32, 59), c=LINE, w=4.4)
    ic.path(d_poly([(24, 8), (40, 8), (40, 25), (49, 37), (15, 37), (24, 25)]), fill=LINE, stroke=LINE, w=3)
    ic.line((19, 7), (45, 7), c=LINE, w=6)


@icon("flat/suppress")
def i_suppress(ic):
    ic.rect(11, 11, 42, 42, 6, stroke=LINE, sw=NAV)
    ic.line((7, 57), (57, 7), c=LINE, w=NAV, gap=2.4)


@icon("flat/find_kinds")
def i_find_kinds(ic):
    ic.path(d_poly([(7, 9), (57, 9), (38, 32), (38, 56), (26, 49), (26, 32)]), stroke=LINE, w=NAV)


@icon("flat/help")
def i_help(ic):
    ic.circle(32, 32, 25, stroke=LINE, w=NAV)
    ic.text("?", 25, 15, size=21, c=LINE, w=NAV)
    ic.circle(32, 46, 3.4, fill=LINE)


@icon("flat/link")
def i_link(ic):
    _capsule(ic, (14, 50), (27, 37))
    _capsule(ic, (37, 27), (50, 14), gap=2)


@icon("flat/link_broken")
def i_link_broken(ic):
    _capsule(ic, (13, 51), (18, 46), outer=19)
    _capsule(ic, (46, 18), (51, 13), outer=19)
    ic.line((19, 19), (45, 45), c=LINE, w=NAV)


# ---- files and things -------------------------------------------------------------------------------
@icon("flat/folder")
def i_folder(ic):
    ic.path(d_poly([(6, 12), (24, 12), (30, 20), (58, 20), (58, 53), (6, 53)]), stroke=LINE, w=NAV)


@icon("flat/eye")
def i_eye(ic):
    ic.path("M 5 32 Q 32 2 59 32 Q 32 62 5 32 Z", stroke=LINE, w=NAV)
    ic.circle(32, 32, 8, fill=LINE)


@icon("flat/home")
def i_home(ic):
    ic.line((14, 30), (14, 56), (50, 56), (50, 30), c=LINE, w=NAV)
    ic.line((6, 32), (32, 8), (58, 32), c=LINE, w=NAV)
    ic.rect(27, 39, 10, 17, 1, fill=LINE)


@icon("flat/moon")
def i_moon(ic):
    ic.circle(30, 33, 25, fill=LINE)
    ic.circle(41, 23, 19, fill=GAP)


# ---- the view ---------------------------------------------------------------------------------------
@icon("flat/fit")
def i_fit(ic):
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        ic.line((32 - 25 * sx, 32 - 11 * sy), (32 - 25 * sx, 32 - 25 * sy), (32 - 11 * sx, 32 - 25 * sy), c=LINE, w=NAV)
    ic.rect(22, 22, 20, 20, 3, fill=LINE)


@icon("flat/pan")
def i_pan(ic):
    for p in ((32, 5), (32, 59), (5, 32), (59, 32)):
        _arr(ic, (32, 32), p, head=12)


@icon("flat/orbit")
def i_orbit(ic):
    ic.circle(30, 27, 13, fill=LINE)
    ic.arc(30, 33, 24, 152, 368, c=LINE, w=NAV, ry=17)
    ic.head(pol(30, 33, 24, 42, 17), 126, 12, c=LINE)


@icon("flat/spin")
def i_spin(ic):
    ic.arc_arrow(32, 36, 22, 118, 420, c=LINE, w=NAV, head=12, ry=10)
    ic.line((32, 5), (32, 59), c=LINE, w=4.4, gap=2)


@icon("flat/lookat")
def i_lookat(ic):
    ic.line((54, 7), (54, 57), c=LINE, w=6.5)
    _arr(ic, (6, 32), (44, 32), head=13)


@icon("flat/perspective")
def i_perspective(ic):
    ic.path(d_poly([(5, 55), (22, 13), (42, 13), (59, 55)]), stroke=LINE, w=NAV)
    ic.line((32, 13), (32, 55), c=LINE, w=4)
    ic.line((14, 33), (50, 33), c=LINE, w=4)


@icon("flat/nav_settings")
def i_nav_settings(ic):
    ic.circle(32, 32, 25, stroke=LINE, w=NAV)
    ic.path(d_poly([(46, 18), (36.6, 36.6), (18, 46), (27.4, 27.4)]), fill=LINE, stroke=LINE, w=2)


@icon("flat/prefs_navigation")
def i_prefs_navigation(ic):
    _arr(ic, (25, 39), (25, 5), head=12)
    _arr(ic, (25, 39), (59, 39), head=12)
    _arr(ic, (25, 39), (6, 58), head=12)


@icon("flat/grid")
def i_grid(ic):
    ic.rect(7, 7, 50, 50, 3, stroke=LINE, sw=4.4)
    for v in (23.7, 40.3):
        ic.line((v, 7), (v, 57), c=LINE, w=4)
        ic.line((7, v), (57, v), c=LINE, w=4)


@icon("flat/ground_shadow")
def i_ground_shadow(ic):
    ic.rect(17, 6, 30, 30, 3, stroke=LINE, sw=NAV)
    ic.ellipse(32, 51, 26, 7, fill=LINE)


@icon("flat/ambient_occlusion")
def i_ambient_occlusion(ic):
    ic.line((7, 6), (7, 57), (58, 57), c=LINE, w=NAV)
    with ic.clip(d_ellipse(36, 28, 19, 19)):
        ic.circle(36, 28, 19, fill=LINE)
        ic.circle(43, 21, 19, fill=GAP)
    ic.circle(36, 28, 19, stroke=LINE, w=NAV)


@icon("flat/display")
def i_display(ic):
    _monitor(ic)
    ic.circle(32, 26, 8.5, fill=LINE)


@icon("flat/settings_monitor")
def i_settings_monitor(ic):
    _monitor(ic)


@icon("flat/isolate")
def i_isolate(ic):
    ic.circle(32, 32, 25, stroke=LINE, w=NAV)
    ic.rect(22, 22, 20, 20, 3, fill=LINE)


@icon("flat/unisolate")
def i_unisolate(ic):
    ic.arc(30, 32, 24, 42, 318, c=LINE, w=NAV)
    _arr(ic, (22, 32), (60, 32), head=13)


# ---- visual styles ----------------------------------------------------------------------------------
@icon("flat/style")
def i_style(ic):
    ic.path(f"M 32 7 {d_arc(32, 32, 25, 90, 270, move=False)} Z", fill=LINE)
    ic.circle(32, 32, 25, stroke=LINE, w=NAV)


@icon("flat/style_shaded")
def i_style_shaded(ic):
    ic.path(d_poly(_CUBE_OUT), fill=LINE, stroke=LINE, w=3.6)


@icon("flat/style_hidden_edges")
def i_style_hidden_edges(ic):
    _cube_edges(ic, w=4.2)


@icon("flat/style_wireframe")
def i_style_wireframe(ic):
    _cube_edges(ic, w=3)
    ic.line((22, 8), (22, 42), (56, 42), c=LINE, w=3)
    ic.line((22, 42), (8, 56), c=LINE, w=3)


@icon("flat/style_translucent")
def i_style_translucent(ic):
    ic.rect(6, 24, 34, 34, 3, fill=LINE)
    ic.rect(24, 6, 34, 34, 3, stroke=GAP, sw=NAV)
    ic.path(f"M 24 21 L 24 9 A 3 3 0 0 1 27 6 L 55 6 A 3 3 0 0 1 58 9 L 58 37 A 3 3 0 0 1 55 40 L 43 40", stroke=LINE, w=NAV)


# ---- panels and windows -----------------------------------------------------------------------------
@icon("flat/panel_dock_bottom")
def i_panel_dock_bottom(ic):
    _frame(ic)
    ic.rect(6, 37, 52, 17, 5, fill=LINE)


@icon("flat/panel_dock_left")
def i_panel_dock_left(ic):
    _frame(ic)
    ic.rect(6, 10, 21, 44, 5, fill=LINE)


@icon("flat/panel_dock_right")
def i_panel_dock_right(ic):
    _frame(ic)
    ic.rect(37, 10, 21, 44, 5, fill=LINE)


@icon("flat/panel_float")
def i_panel_float(ic):
    _frame(ic)
    ic.rect(19, 21, 26, 22, 3, fill=LINE)


@icon("flat/panel_popout")
def i_panel_popout(ic):
    ic.line((27, 12), (8, 12), (8, 56), (52, 56), (52, 37), c=LINE, w=NAV)
    _arr(ic, (27, 37), (57, 7), head=13)


@icon("flat/panel_reset_height")
def i_panel_reset_height(ic):
    ic.line((8, 7), (56, 7), c=LINE, w=NAV)
    ic.line((8, 57), (56, 57), c=LINE, w=NAV)
    _arr(ic, (32, 17), (32, 47), head=11, both=True)


@icon("flat/window_here")
def i_window_here(ic):
    _frame(ic)
    ic.line((8, 23), (56, 23), c=LINE, w=4)
    ic.circle(32, 38, 7, fill=LINE)


@icon("flat/window_other")
def i_window_other(ic):
    ic.rect(20, 7, 38, 30, 4, stroke=LINE, sw=NAV)
    ic.rect(6, 25, 38, 32, 4, fill=GAP, stroke=GAP, sw=NAV + 4)
    ic.rect(6, 25, 38, 32, 4, stroke=LINE, sw=NAV)
    ic.line((8, 36), (42, 36), c=LINE, w=4)


@icon("small/window_here")
def i_small_window_here(ic):
    ic.rect(6, 9, 52, 46, 5, stroke=LINE, sw=6)
    ic.rect(6, 9, 52, 16, 5, fill=LINE)
    ic.circle(32, 39, 8, fill=LINE)


@icon("small/window_other")
def i_small_window_other(ic):
    ic.rect(22, 7, 35, 30, 4, stroke=LINE, sw=6)
    ic.rect(6, 25, 36, 32, 4, fill=GAP, stroke=GAP, sw=5)
    ic.rect(6, 25, 36, 32, 4, fill=LINE)


# ---- what a drag moves ------------------------------------------------------------------------------
@icon("flat/drag_assembly")
def i_drag_assembly(ic):
    _blocks(ic, 0, (True, True, True))
    _arr(ic, (7, 52), (57, 52), head=10, both=True)


@icon("flat/drag_subassembly")
def i_drag_subassembly(ic):
    _blocks(ic, 0, (False, True, True))
    _arr(ic, (7, 52), (57, 52), head=10, both=True)


@icon("flat/drag_joint")
def i_drag_joint(ic):
    ic.line((11, 38), (32, 13), c=LINE, w=7)
    ic.line((53, 38), (32, 13), c=LINE, w=7)
    ic.circle(32, 13, 9, fill=GAP)
    ic.circle(32, 13, 5.5, stroke=LINE, w=4.4)
    _arr(ic, (7, 52), (57, 52), head=10, both=True)


@icon("flat/drag_none")
def i_drag_none(ic):
    _blocks(ic, 10, (False, False, False))
    ic.line((8, 58), (56, 6), c=LINE, w=NAV, gap=2.4)


# ---- what a click selects ---------------------------------------------------------------------------
@icon("flat/select_faces_edges")
def i_select_faces_edges(ic):
    ic.line((7, 19), (7, 41), (29, 41), (29, 19), c=LINE, w=4.2)
    ic.line((29, 41), (39, 31), (39, 9), c=LINE, w=4.2)
    ic.path(d_poly([(7, 19), (17, 9), (39, 9), (29, 19)]), fill=LINE, stroke=LINE, w=4.2)
    _cursor(ic)


@icon("flat/select_bodies")
def i_select_bodies(ic):
    ic.path(d_poly([(7, 19), (17, 9), (39, 9), (39, 31), (29, 41), (7, 41)]), fill=LINE, stroke=LINE, w=4.2)
    _cursor(ic)


@icon("flat/select_features")
def i_select_features(ic):
    ic.rect(5, 25, 36, 17, 2, fill=LINE)
    ic.rect(14, 6, 18, 16, 2, fill=LINE)
    _cursor(ic)


@icon("flat/select_parts")
def i_select_parts(ic):
    ic.path(d_poly(gear_pts(23, 23, 19, teeth=8, depth=5.5)) + " " + d_ellipse(23, 23, 6, 6), fill=LINE, evenodd=True)
    _cursor(ic)


@icon("flat/select_components")
def i_select_components(ic):
    ic.rect(14, 5, 16, 16, 2, fill=LINE)
    ic.rect(4, 25, 16, 16, 2, fill=LINE)
    ic.rect(24, 25, 16, 16, 2, fill=LINE)
    _cursor(ic)


@icon("flat/select_sketch")
def i_select_sketch(ic):
    ic.path("M 8 40 L 8 9 L 26 9 A 13 13 0 0 1 39 22 L 39 40 Z", stroke=LINE, w=4.2)
    for x, y in ((8, 40), (8, 9)):
        ic.circle(x, y, 5, fill=LINE)
    _cursor(ic)


# ---- preference pages -------------------------------------------------------------------------------
@icon("flat/prefs_appearance")
def i_prefs_appearance(ic):
    ic.rect(7, 7, 40, 17, 4, fill=LINE)
    ic.line((47, 15), (56, 15), (56, 32), (30, 32), (30, 40), c=LINE, w=4.4)
    ic.rect(24.5, 39, 11, 20, 3, fill=LINE)


@icon("flat/prefs_design")
def i_prefs_design(ic):
    ic.path("M 9 7 L 30 7 L 30 32 L 57 32 L 57 57 L 9 57 Z " + d_ellipse(42, 44.5, 6, 6), fill=LINE, stroke=LINE, w=3, evenodd=True)


@icon("flat/prefs_general")
def i_prefs_general(ic):
    for y, x in ((13, 22), (32, 43), (51, 27)):
        ic.line((7, y), (57, y), c=LINE, w=4.4)
        ic.circle(x, y, 9.4, fill=GAP)
        ic.circle(x, y, 7, fill=LINE)


@icon("flat/prefs_graphics")
def i_prefs_graphics(ic):
    _frame(ic)
    ic.path(d_poly([(12, 48), (25, 29), (34, 41), (41, 33), (52, 48)]), fill=LINE, stroke=LINE, w=3)
    ic.circle(44, 22, 5, fill=LINE)


@icon("flat/prefs_layout")
def i_prefs_layout(ic):
    _frame(ic, 6, 8, 52, 48)
    ic.line((24, 9), (24, 55), c=LINE, w=4)
    ic.line((25, 28), (57, 28), c=LINE, w=4)


@icon("flat/prefs_mouse3d")
def i_prefs_mouse3d(ic):
    ic.rect(18, 8, 28, 26, 10, stroke=LINE, sw=NAV)
    ic.rect(5, 41, 54, 16, 8, fill=LINE)


@icon("flat/settings_mouse")
def i_settings_mouse(ic):
    ic.rect(15, 5, 34, 54, 17, stroke=LINE, sw=NAV)
    ic.line((32, 16), (32, 27), c=LINE, w=NAV)


@icon("flat/prefs_pen")
def i_prefs_pen(ic):
    ic.line((28, 36), (51, 13), c=LINE, w=12)
    ic.path(d_poly([(7, 57), (13, 39), (25, 51)]), fill=LINE, stroke=LINE, w=2)


@icon("flat/prefs_sketch")
def i_prefs_sketch(ic):
    ic.path("M 10 53 L 10 12 L 36 12 A 18 18 0 0 1 54 30 L 54 53 Z", stroke=LINE, w=4.4)
    for x, y in ((10, 53), (10, 12), (54, 53)):
        ic.circle(x, y, 8, fill=GAP)
        ic.circle(x, y, 5.6, fill=LINE)


@icon("flat/prefs_plugins")
def i_prefs_plugins(ic):
    ic.rect(7, 22, 36, 36, 3, fill=LINE)
    ic.circle(25, 16, 8.5, fill=LINE)
    ic.circle(49, 40, 8.5, fill=LINE)


@icon("flat/settings_plug")
def i_settings_plug(ic):
    ic.line((23, 6), (23, 18), c=LINE, w=NAV)
    ic.line((41, 6), (41, 18), c=LINE, w=NAV)
    ic.path("M 13 20 L 51 20 L 51 29 A 19 19 0 0 1 13 29 Z", fill=LINE, stroke=LINE, w=3)
    ic.line((32, 48), (32, 59), c=LINE, w=NAV)


@icon("flat/prefs_shortcuts")
def i_prefs_shortcuts(ic):
    ic.rect(7, 7, 50, 50, 9, stroke=LINE, sw=NAV)
    _arr(ic, (32, 46), (32, 17), head=14)


@icon("flat/settings_keyboard")
def i_settings_keyboard(ic):
    ic.rect(4, 14, 56, 36, 6, stroke=LINE, sw=NAV)
    for x in (16, 26.7, 37.3, 48):
        ic.circle(x, 26, 3, fill=LINE)
    ic.line((20, 39), (44, 39), c=LINE, w=4.4)


@icon("flat/prefs_tools")
def i_prefs_tools(ic):
    ic.line((12, 52), (36, 28), c=LINE, w=9)
    ic.circle(43, 21, 14.5, fill=LINE)
    ic.line((45, 19), (55, 9), c=GAP, w=9)


@icon("flat/settings_palette")
def i_settings_palette(ic):
    ic.circle(32, 32, 26, fill=LINE)
    for x, y in ((18, 28), (30, 17), (45, 23)):
        ic.circle(x, y, 4.6, fill=GAP)
    ic.circle(45, 47, 9.5, fill=GAP)


# ---- small ------------------------------------------------------------------------------------------
@icon("small/as_built")
def i_small_as_built(ic):
    ic.rect(4, 14, 28, 36, 3, fill=P2)
    ic.rect(32, 14, 28, 36, 3, fill=P3)
    ic.dot(32, 32, 9, c=A3, gap=2.4)


@icon("small/joint")
def i_small_joint(ic):
    ic.rect(5, 38, 54, 18, 3, fill=P2)
    ic.rect(38, 5, 18, 51, 3, fill=P3)
    ic.dot(47, 47, 9, c=A3, gap=2.4)


@icon("small/curvature_comb")
def i_small_curvature_comb(ic):
    for p, q in (((9, 50), (5, 38)), ((20, 43), (16, 23)), ((32, 40), (32, 8)), ((44, 43), (48, 23)), ((55, 50), (59, 38))):
        ic.line(p, q, c=A2, w=4.2)
    ic.spline((5, 53), (20, 43), (32, 40), (44, 43), (59, 53), c=A3, w=6.5)


@icon("small/interference")
def i_small_interference(ic):
    ic.rect(4, 4, 36, 36, 3, fill=P2)
    ic.rect(24, 24, 36, 36, 3, fill=P3)
    ic.rect(24, 24, 16, 16, fill=A3)


@icon("small/iso_analysis")
def i_small_iso_analysis(ic):
    ic.path("M 5 50 Q 16 10 58 9 L 54 56 Q 28 44 5 50 Z", fill=P2)
    ic.spline((31, 16), (27, 32), (29, 47), c=A3, w=4.6)
    ic.spline((12, 34), (32, 30), (56, 32), c=A3, w=4.6)


@icon("small/pattern")
def i_small_pattern(ic):
    for i, (x, y) in enumerate(((5, 5), (35, 5), (5, 35), (35, 35))):
        ic.rect(x, y, 24, 24, 2, fill=P3 if i == 0 else A2)


@icon("small/section")
def i_small_section(ic):
    ic.path(f"M 36 6 {d_arc(36, 32, 26, 90, 270, move=False)} Z", fill=P2)
    ic.line((36, 5), (36, 59), c=A3, w=7)


# ---- workspaces -------------------------------------------------------------------------------------
@icon("workspace/ws_animate")
def i_ws_animate(ic):
    ic.box(27, 24, 23, 24, d=8, front=A2, top=A1, side=A3)
    ic.line((5, 23), (19, 23), c=A3, w=NAV)
    ic.line((11, 34), (19, 34), c=A3, w=NAV)
    ic.line((5, 45), (19, 45), c=A3, w=NAV)


@icon("workspace/ws_drawing")
def i_ws_drawing(ic):
    ic.rect(4, 9, 56, 46, 3, fill=P2)
    ic.rect(39, 42, 17, 9, fill=P3)
    ic.path(d_rect(11, 16, 22, 20) + " " + d_ellipse(22, 26, 5, 5), fill=A2, evenodd=True)
    ic.rect(41, 16, 11, 20, fill=A1)
    ic.arrow((11, 45), (33, 45), c=A3, w=3, head=6, both=True)


@icon("workspace/ws_render")
def i_ws_render(ic):
    ic.ellipse(34, 54, 23, 5.5, fill=P3)
    ic.circle(32, 29, 24, fill=A3)
    with ic.clip(d_ellipse(32, 29, 24, 24)):
        ic.circle(27, 24, 23, fill=A2)
    ic.circle(23, 20, 7, fill=A1)
