"""The icons that set the style: basic solids, the commonest features, and a few of each family.

Read these before drawing others, and reuse their vocabulary:
  grey block = the existing part, accent tones = what the command adds or changes,
  accent arrow = movement, eraser gap around anything drawn across something else.
"""
from lib import *  # noqa: F401,F403


# ---- basic solids ---------------------------------------------------------------------------------
@icon("model/box")
def box(ic):
    ic.box(11, 22, 32, 32, d=11, front=A2, top=A1, side=A3)


@icon("model/cylinder")
def cylinder(ic):
    ic.cyl(32, 15, 19, 36, body=A2, top=A1)


@icon("model/sphere")
def sphere(ic):
    ic.circle(32, 32, 25, fill=A2)
    ic.arc(32, 32, 25, 180, 360, c=A1, w=THIN, ry=8)
    ic.arc(32, 32, 17, 110, 160, c=A1, w=THIN)


@icon("model/cone")
def cone(ic):
    ic.path(f"M 32 6 L 54 50 A 22 8 0 0 1 10 50 Z", fill=A2)
    ic.arc(32, 50, 22, 180, 360, c=A1, w=THIN, ry=8)


@icon("model/torus")
def torus(ic):
    ic.path(d_ellipse(32, 32, 27, 17) + " " + d_ellipse(32, 30, 11, 5), fill=A2, evenodd=True)
    ic.arc(32, 30, 11, 180, 360, c=A1, w=THIN, ry=5)


@icon("model/coil")
def coil(ic):
    for i, y in enumerate((14, 26, 38, 50)):
        ic.arc(32, y, 20, 180, 360, c=A1, w=W, ry=6)
    for y in (14, 26, 38):
        ic.line((12, y), (52, y + 12), c=A3, w=W)
    ic.arc(32, 14, 20, 0, 180, c=A3, w=W, ry=6)


@icon("model/body")
def body(ic):
    ic.box(10, 30, 34, 22, d=10)
    ic.box(10, 18, 16, 12, d=10)


@icon("model/component")
def component(ic):
    ic.box(8, 34, 22, 20, d=7)
    ic.box(30, 34, 22, 20, d=7, front=A2, top=A1, side=A3)
    ic.box(19, 14, 22, 20, d=7)


@icon("small/component")
def component_small(ic):
    ic.box(6, 36, 24, 22, d=0)
    ic.box(34, 36, 24, 22, d=0, front=A2)
    ic.box(20, 8, 24, 22, d=0)


# ---- common features ------------------------------------------------------------------------------
@icon("model/extrude")
def extrude(ic):
    ic.slab(6, 40, 40, 18, skew=12, fill=P2)
    ic.box(17, 24, 18, 22, d=6, front=A2, top=A1, side=A3)
    ic.arrow((44, 30), (44, 6))


@icon("model/extrude_cut")
def extrude_cut(ic):
    ic.box(8, 28, 38, 26, d=10)
    ic.poly((20, 23), (26, 17), (42, 17), (36, 23), fill=A3)
    ic.arrow((31, 5), (31, 21), gap=1.2)
    ic.dashed((22, 30), (22, 44), (36, 44), (36, 30), c=INK, w=2)


@icon("model/revolve")
def revolve(ic):
    ic.path("M 32 24 L 44 24 L 52 38 L 44 58 L 32 58 Z", fill=A2)
    ic.path("M 32 24 L 20 24 L 12 38 L 20 58 L 32 58 Z", fill=A1)
    ic.axis((32, 16), (32, 61), c=GUIDE)
    ic.arc_arrow(32, 13, 19, -30, 215, ry=8, c=A3)


@icon("model/sweep")
def sweep(ic):
    ic.spline((14, 54), (16, 34), (32, 26), (50, 12), c=A1, w=13)
    ic.spline((14, 54), (16, 34), (32, 26), (50, 12), c=GUIDE, w=THIN, dash=(4, 4.5))
    ic.ellipse(14, 54, 7.5, 4, fill=A3)


@icon("model/loft")
def loft(ic):
    ic.path("M 8 54 C 10 34 24 24 24 12 L 44 12 C 44 26 56 34 56 54 Z", fill=A1)
    ic.ellipse(32, 54, 24, 6, fill=A3)
    ic.ellipse(34, 12, 10, 3.5, fill=A3)


@icon("model/hole")
def hole(ic):
    ic.box(8, 28, 40, 26, d=10)
    ic.ellipse(32, 23, 11, 3.6, fill=A3)
    ic.dashed((22, 30), (22, 46), (42, 46), (42, 30), c=INK, w=2)


@icon("model/fillet")
def fillet(ic):
    ic.path("M 8 56 L 8 30 A 22 22 0 0 1 30 8 L 56 8 L 56 56 Z", fill=P2)
    ic.arc(30, 30, 22, 90, 180, c=A3, w=5)


@icon("model/chamfer")
def chamfer(ic):
    ic.poly((8, 56), (8, 30), (30, 8), (56, 8), (56, 56), fill=P2)
    ic.line((8, 30), (30, 8), c=A3, w=5)


@icon("model/shell")
def shell(ic):
    ic.path(d_rect(8, 14, 48, 42, 4) + " " + d_rect(17, 6, 30, 41, 0), fill=P2, evenodd=True)
    ic.line((17, 15), (17, 47), (47, 47), (47, 15), c=A3, w=THIN)


@icon("model/mirror")
def mirror(ic):
    ic.axis((32, 4), (32, 60), c=A3)
    ic.poly((26, 14), (26, 50), (6, 50), fill=P2)
    ic.poly((38, 14), (38, 50), (58, 50), fill=A1, stroke=A3, w=THIN)


@icon("model/pattern_rect")
def pattern_rect(ic):
    for i, (x, y) in enumerate(((8, 8), (36, 8), (8, 36), (36, 36))):
        ic.rect(x, y, 20, 20, 3, fill=P2 if i == 0 else A2)


@icon("model/pattern_circ")
def pattern_circ(ic):
    ic.circle(32, 32, 21, stroke=GUIDE, w=2, dash=(3, 4))
    for i in range(6):
        x, y = pol(32, 32, 21, 90 + i * 60)
        ic.circle(x, y, 7, fill=P2 if i == 0 else A2)


@icon("model/combine")
def combine(ic):
    ic.path(d_rect(6, 6, 34, 34, 4), fill=A2)
    ic.path(d_ellipse(40, 40, 18, 18), fill=A2)
    ic.plus(40, 40, 7, c=GAP, w=4)


@icon("model/move")
def move(ic):
    ic.arrow((32, 32), (32, 5))
    ic.arrow((32, 32), (32, 59))
    ic.arrow((32, 32), (5, 32))
    ic.arrow((32, 32), (59, 32))
    ic.rect(25, 25, 14, 14, 3, fill=P3)


# ---- sketch -----------------------------------------------------------------------------------------
@icon("model/line")
def line(ic):
    ic.line((12, 50), (52, 14), c=A3)
    ic.ring(12, 50, 4.4, c=A3, w=3)
    ic.ring(52, 14, 4.4, c=A3, w=3)


@icon("model/circle")
def circle(ic):
    ic.circle(32, 32, 23, stroke=A3)
    ic.line((32, 32), (48.3, 15.7), c=GUIDE, w=2)
    ic.dot(32, 32, 3.4)


@icon("model/rect")
def rect(ic):
    ic.rect(8, 15, 48, 34, stroke=A3)
    ic.ring(8, 15, 4.4, c=A3, w=3)
    ic.ring(56, 49, 4.4, c=A3, w=3)


@icon("model/c_parallel")
def c_parallel(ic):
    ic.line((10, 46), (40, 12), c=A3, w=5)
    ic.line((24, 52), (54, 18), c=A3, w=5)


@icon("model/dimension")
def dimension(ic):
    ic.line((9, 18), (9, 54), c=LINE, w=THIN)
    ic.line((55, 18), (55, 54), c=LINE, w=THIN)
    ic.arrow((9, 26), (55, 26), both=True, head=8, w=3.4)
    ic.rect(20, 36, 24, 14, 3, fill=A1)


# ---- construction -----------------------------------------------------------------------------------
@icon("model/plane")
def plane(ic):
    ic.plane(5, 16, 40, 32, skew=14)


@icon("model/axis")
def axis(ic):
    ic.axis((8, 56), (56, 8), w=W)


@icon("model/point")
def point(ic):
    ic.line((32, 10), (32, 54), c=GUIDE, w=2)
    ic.line((10, 32), (54, 32), c=GUIDE, w=2)
    ic.dot(32, 32, 8)


# ---- documents and utilities ------------------------------------------------------------------------
@icon("model/new")
def new(ic):
    ic.sheet(12, 6, 36, 48)
    ic.badge(46, 48, "plus")


@icon("model/open")
def open_(ic):
    ic.folder()
    ic.arrow((32, 46), (32, 24), gap=1.2)


@icon("model/delete")
def delete(ic):
    ic.rect(14, 18, 36, 40, 5, fill=P2)
    ic.rect(8, 10, 48, 8, 3, fill=P3)
    ic.rect(25, 4, 14, 8, 3, fill=P3)
    for x in (24, 32, 40):
        ic.line((x, 27), (x, 49), c=A3, w=3.2)


@icon("model/copy")
def copy(ic):
    ic.rect(8, 6, 32, 38, 4, fill=P3)
    ic.rect(22, 18, 34, 40, 4, stroke=GAP, sw=4, fill=GAP)
    ic.rect(22, 18, 34, 40, 4, fill=A2)


@icon("model/placeholder")
def placeholder(ic):
    ic.rect(10, 10, 44, 44, 8, stroke=GUIDE, sw=THIN, dash=(5, 5))
    ic.text("?", 26.5, 21, size=22, c=GUIDE, w=4)
    ic.dot(32, 49.5, 2.4, c=GUIDE)


# ---- flat (single colour) ---------------------------------------------------------------------------
@icon("flat/save")
def save(ic):
    ic.path("M 8 12 A 4 4 0 0 1 12 8 L 44 8 L 56 20 L 56 52 A 4 4 0 0 1 52 56 L 12 56 A 4 4 0 0 1 8 52 Z", stroke=LINE, w=NAV)
    ic.rect(20, 36, 24, 20, stroke=LINE, sw=4)
    ic.line((22, 9), (22, 20), (38, 20), (38, 9), c=LINE, w=4)


@icon("flat/undo")
def undo(ic):
    ic.path("M 12 22 L 38 22 A 14 14 0 0 1 38 50 L 22 50", stroke=LINE, w=NAV)
    ic.line((22, 11), (11, 22), (22, 33), c=LINE, w=NAV)


@icon("flat/redo")
def redo(ic):
    ic.path("M 52 22 L 26 22 A 14 14 0 0 0 26 50 L 42 50", stroke=LINE, w=NAV)
    ic.line((42, 11), (53, 22), (42, 33), c=LINE, w=NAV)


@icon("flat/close")
def close(ic):
    ic.cross(32, 32, 17, c=LINE, w=NAV)


@icon("flat/zoom")
def zoom(ic):
    ic.circle(27, 27, 17, stroke=LINE, w=NAV)
    ic.line((40, 40), (56, 56), c=LINE, w=6.5)


@icon("flat/settings")
def settings(ic):
    ic.path(d_poly(gear_pts(32, 32, 26, teeth=8, depth=7)) + " " + d_ellipse(32, 32, 8.5, 8.5), fill=LINE, evenodd=True)


# ---- workspaces -------------------------------------------------------------------------------------
@icon("workspace/ws_design")
def ws_design(ic):
    ic.box(9, 24, 32, 30, d=12, front=A2, top=A1, side=A3)
    ic.circle(25, 39, 7, fill=GAP)
