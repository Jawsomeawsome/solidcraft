"""Checks an icon SVG against what the app's icon reader accepts, and draws it for contact sheets.

The checks follow `crates/icon-svg/src/lib.rs` (the reader) and
`crates/look/icons/design/tools/lint_icons.py` (the repository's own lint), read as specifications.
The rasteriser is a small stand-in for the app's, good enough to look at the drawings; it needs
Pillow, which only the contact sheet uses.
"""
import math
import re
import xml.etree.ElementTree as ET

ROLES = {  # source identifier: (role, light, dark), from crates/color/inputs/palette.toml
    "#34465b": ("ink", "#34465b", "#1f2021"),
    "#e2e8ef": ("passive-1", "#e2e8ef", "#8da3c3"),
    "#b8c3cf": ("passive-2", "#b8c3cf", "#6d81a2"),
    "#8e9faf": ("passive-3", "#8e9faf", "#546782"),
    "#ffffff": ("gap", None, None),
    "#6f879c": ("guide", "#6f879c", "#8093a4"),
    "#b9ddf8": ("active-1", "#b9ddf8", "#4ea1dc"),
    "#328bd3": ("active-2", "#328bd3", "#3287d1"),
    "#236ead": ("active-3", "#236ead", "#2976b8"),
    "#f1d2af": ("component-orange-1", "#f1d2af", "#ba8f6a"),
    "#c06f00": ("component-orange-2", "#c06f00", "#b86f04"),
    "#a45000": ("component-orange-3", "#a45000", "#95682d"),
    "#e5d99b": ("component-yellow-1", "#e5d99b", "#a9985f"),
    "#a28200": ("component-yellow-2", "#a28200", "#9a8100"),
    "#826700": ("component-yellow-3", "#826700", "#857100"),
}
LINE = ("#34465b", "#dbe4ee")  # currentColor, light and dark
ACCENTS = {  # what the app turns active-1/2/3 into, light theme, for previews of accented icons
    "sketch": ("#bfe2cc", "#439a65", "#057f45"),
    "constraint": ("#f0cfca", "#c1685f", "#ca473d"),
    "surface": ("#f1d2af", "#c06f00", "#a45000"),
}
TAGS = {"svg", "title", "path", "circle", "defs", "clipPath", "g"}
FAMILIES = {"model", "small", "flat", "workspace"}
MAX_RENDER_WORK = 1024
NS = "{http://www.w3.org/2000/svg}"


# ---- geometry ------------------------------------------------------------------------------------
def _arc_points(x1, y1, rx, ry, rot, large, sweep, x2, y2):
    rx, ry = abs(rx), abs(ry)
    if rx < 1e-6 or ry < 1e-6 or (abs(x1 - x2) < 1e-6 and abs(y1 - y2) < 1e-6):
        return [(x2, y2)]
    phi = math.radians(rot)
    sp, cp = math.sin(phi), math.cos(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    x1p, y1p = cp * dx + sp * dy, -sp * dx + cp * dy
    lam = x1p * x1p / (rx * rx) + y1p * y1p / (ry * ry)
    if lam > 1:
        rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p
    den = rx * rx * y1p * y1p + ry * ry * x1p * x1p
    coef = (-1 if large == sweep else 1) * math.sqrt(max(0, num / den)) if den else 0
    cxp, cyp = coef * rx * y1p / ry, -coef * ry * x1p / rx
    cx, cy = cp * cxp - sp * cyp + (x1 + x2) / 2, sp * cxp + cp * cyp + (y1 + y2) / 2

    def ang(ux, uy, vx, vy):
        return math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)

    ux, uy = (x1p - cxp) / rx, (y1p - cyp) / ry
    theta = ang(1, 0, ux, uy)
    dtheta = ang(ux, uy, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not sweep and dtheta > 0:
        dtheta -= math.tau
    elif sweep and dtheta < 0:
        dtheta += math.tau
    steps = max(4, int(abs(dtheta) / math.tau * 72))
    out = []
    for i in range(1, steps + 1):
        a = theta + dtheta * i / steps
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cx + cp * x - sp * y, cy + sp * x + cp * y))
    return out


def flatten(d):
    """Path data as a list of (points, closed) subpaths."""
    toks = re.findall(r"[A-Za-z]|-?\d*\.?\d+", d)
    subs, cur, closed = [], [], False
    i, cmd, x, y = 0, " ", 0.0, 0.0

    def num():
        nonlocal i
        v = float(toks[i])
        i += 1
        return v

    def end():
        nonlocal cur, closed
        if len(cur) > 1:
            subs.append((cur, closed))
        cur, closed = [], False

    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]
            i += 1
        if cmd == "M":
            end()
            x, y = num(), num()
            cur = [(x, y)]
            cmd = "L"
        elif cmd == "L":
            x, y = num(), num()
            cur.append((x, y))
        elif cmd == "C":
            v = [num() for _ in range(6)]
            for k in range(1, 17):
                t = k / 16
                m = 1 - t
                cur.append((m**3 * x + 3 * m * m * t * v[0] + 3 * m * t * t * v[2] + t**3 * v[4], m**3 * y + 3 * m * m * t * v[1] + 3 * m * t * t * v[3] + t**3 * v[5]))
            x, y = v[4], v[5]
        elif cmd == "Q":
            v = [num() for _ in range(4)]
            for k in range(1, 13):
                t = k / 12
                m = 1 - t
                cur.append((m * m * x + 2 * m * t * v[0] + t * t * v[2], m * m * y + 2 * m * t * v[1] + t * t * v[3]))
            x, y = v[2], v[3]
        elif cmd == "A":
            rx, ry, rot, large, sweep, ex, ey = [num() for _ in range(7)]
            cur += _arc_points(x, y, rx, ry, rot, large != 0, sweep != 0, ex, ey)
            x, y = ex, ey
        elif cmd == "Z":
            if cur:
                closed = True
                x, y = cur[0]
                start = cur[0]
                end()
                cur = [start]  # a path may go on after Z from the start point
            cmd = " "
        else:
            raise ValueError(f"path command {cmd} is not supported")
    if len(cur) > 1:
        end()
    return subs


def circle_subpath(cx, cy, r):
    return [([(cx + r * math.cos(math.tau * k / 48), cy + r * math.sin(math.tau * k / 48)) for k in range(48)], True)]


# ---- checks --------------------------------------------------------------------------------------
def check(text, family, name):
    """The reasons the app (or the repository's lint) would refuse this icon; empty when it is fine."""
    bad = []
    try:
        root = ET.fromstring(text)
    except ET.ParseError as e:
        return [f"not well-formed XML: {e}"]
    if family not in FAMILIES:
        bad.append(f"unknown family {family}")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        bad.append("the file name must be lower_snake_case")
    if root.tag != NS + "svg":
        bad.append("the root must be <svg> in the SVG namespace")
    if root.get("viewBox") != "0 0 64 64":
        bad.append("viewBox must be 0 0 64 64")
    for a in ("width", "height"):
        if root.get(a):
            bad.append(f"{a} attribute on <svg>")
    if "'" in text:
        bad.append("use double quotes only")
    ids, clips, work = [], set(), [0]
    box = [64.0, 64.0, 0.0, 0.0]
    painted = [0]

    def walk(e, in_clip):
        for c in e:
            tag = c.tag.replace(NS, "")
            if tag not in TAGS:
                bad.append(f"element <{tag}> is not allowed")
                continue
            for a in ("transform", "style", "class", "mask"):
                if c.get(a) is not None:
                    bad.append(f"{a} attribute on <{tag}>")
            if c.get("id"):
                ids.append(c.get("id"))
            if tag == "clipPath":
                if not c.get("id"):
                    bad.append("clipPath without id")
                clips.add(c.get("id"))
                work[0] += len(c)
            if tag == "g":
                work[0] += 1
                ref = c.get("clip-path")
                if ref is not None:
                    m = re.fullmatch(r"url\(#(.+)\)", ref)
                    if not m or m.group(1) not in clips:
                        bad.append(f"clip-path {ref} does not name a clipPath defined before it")
            if tag in ("path", "circle"):
                work[0] += 1
                subs = []
                if tag == "path":
                    d = c.get("d", "")
                    if not d or not re.fullmatch(r"[MLCQAZ0-9 .\-]+", d):
                        bad.append("path data may use only absolute M L C Q A Z and plain numbers")
                    else:
                        try:
                            subs = flatten(d)
                        except (ValueError, IndexError) as e:
                            bad.append(f"path data: {e}")
                        if not subs or not d.lstrip().startswith("M"):
                            bad.append("empty path, or a path that does not start with M")
                else:
                    try:
                        cx, cy, r = (float(c.get(k)) for k in ("cx", "cy", "r"))
                        if r <= 0:
                            bad.append("circle radius must be positive")
                        subs = circle_subpath(cx, cy, r)
                    except (TypeError, ValueError):
                        bad.append("circle needs numeric cx, cy and r")
                fill, stroke = c.get("fill"), c.get("stroke")
                for k, v in (("fill", fill), ("stroke", stroke)):
                    if v in (None, "none") or in_clip:
                        continue
                    if v == "currentColor":
                        continue
                    if v.lower() not in ROLES:
                        bad.append(f'{k}="{v}" is not a palette colour')
                    elif family == "flat" and v.lower() != "#ffffff":
                        bad.append(f"flat icons are single colour: use currentColor, not {v}")
                half = 0.0
                if stroke not in (None, "none"):
                    if not c.get("stroke-width"):
                        bad.append("stroke without stroke-width")
                    else:
                        half = float(c.get("stroke-width")) / 2
                    if c.get("stroke-linejoin") != "round" or c.get("stroke-linecap") != "round":
                        bad.append("strokes need round joins and caps")
                if not in_clip and fill in (None, "none") and stroke in (None, "none"):
                    bad.append(f"<{tag}> without paint")
                if not in_clip:
                    visible = [v for v in (fill, stroke) if v not in (None, "none") and v.lower() != "#ffffff"]
                    painted[0] += len(visible)
                    for pts, _ in subs:
                        for x, y in pts:
                            box[0], box[1] = min(box[0], x - half), min(box[1], y - half)
                            box[2], box[3] = max(box[2], x + half), max(box[3], y + half)
            walk(c, in_clip or tag == "clipPath")

    walk(root, False)
    if len(ids) != len(set(ids)):
        bad.append("duplicate ids")
    if work[0] > MAX_RENDER_WORK:
        bad.append("too many elements for the app's render budget")
    if not painted[0]:
        bad.append("nothing visible is drawn")
    elif box[0] < 0.5 or box[1] < 0.5 or box[2] > 63.5 or box[3] > 63.5:
        bad.append("artwork reaches outside the 64 x 64 canvas: (%.1f, %.1f) to (%.1f, %.1f)" % tuple(box))
    return bad


# ---- drawing (Pillow) ------------------------------------------------------------------------------
def _rgb(h):
    return tuple(int(h[i : i + 2], 16) for i in (1, 3, 5))


def _paint(value, dark, accent):
    """(rgb or None for the eraser) for a fill or stroke value."""
    if value == "currentColor":
        return _rgb(LINE[1 if dark else 0])
    role, light, dk = ROLES[value.lower()]
    if role == "gap":
        return None
    if accent and not dark and role.startswith("active-"):
        return _rgb(ACCENTS[accent][int(role[-1]) - 1])
    return _rgb(dk if dark else light)


def _dashes(pts, closed, dash):
    if closed:
        pts = pts + [pts[0]]
    out, cur, on, k, left = [], [pts[0]], True, 0, dash[0]
    for a, b in zip(pts, pts[1:]):
        seg = math.hypot(b[0] - a[0], b[1] - a[1])
        pos = 0.0
        while seg - pos > left:
            pos += left
            p = (a[0] + (b[0] - a[0]) * pos / seg, a[1] + (b[1] - a[1]) * pos / seg)
            if on:
                out.append(cur + [p])
            cur, on = [p], not on
            k = (k + 1) % len(dash)
            left = dash[k]
        left -= seg - pos
        cur.append(b)
    if on and len(cur) > 1:
        out.append(cur)
    return out


def render(text, px=64, dark=False, accent=None, ss=4):
    """The icon as an RGBA Pillow image, `px` square."""
    from PIL import Image, ImageChops, ImageDraw

    size = px * ss
    k = size / 64
    root = ET.fromstring(text)
    clips = {}

    def coverage(el, fill_only=False):
        tag = el.tag.replace(NS, "")
        subs = flatten(el.get("d")) if tag == "path" else circle_subpath(*(float(el.get(a)) for a in ("cx", "cy", "r")))
        scaled = [([(x * k, y * k) for x, y in pts], closed) for pts, closed in subs]
        fill_mask = stroke_mask = None
        fill, stroke = el.get("fill"), el.get("stroke")
        if fill_only or fill not in (None, "none"):
            fill_mask = Image.new("L", (size, size), 0)
            evenodd = el.get("fill-rule") == "evenodd"
            for pts, _ in scaled:
                if len(pts) < 3:
                    continue
                one = Image.new("L", (size, size), 0)
                ImageDraw.Draw(one).polygon(pts, fill=255)
                fill_mask = ImageChops.difference(fill_mask, one) if evenodd else ImageChops.lighter(fill_mask, one)
        if not fill_only and stroke not in (None, "none"):
            stroke_mask = Image.new("L", (size, size), 0)
            draw = ImageDraw.Draw(stroke_mask)
            w = float(el.get("stroke-width", 1)) * k
            dash = [float(v) * k for v in re.split(r"[ ,]+", el.get("stroke-dasharray", "").strip()) if v]
            if len(dash) % 2:
                dash = dash * 2
            for pts, closed in scaled:
                runs = _dashes(pts, closed, dash) if dash else [pts + [pts[0]] if closed else pts]
                for run in runs:
                    if len(run) > 1:
                        draw.line(run, fill=255, width=max(1, round(w)))
                    for x, y in run:
                        draw.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=255)
        return fill_mask, stroke_mask

    def put(layer, mask, value):
        rgb = _paint(value, dark, accent)
        if rgb is None:  # the eraser
            r, g, b, a = layer.split()
            a = ImageChops.multiply(a, ImageChops.invert(mask))
            return Image.merge("RGBA", (r, g, b, a))
        top = Image.new("RGBA", (size, size), rgb + (0,))
        top.putalpha(mask)
        return Image.alpha_composite(layer, top)

    def draw_items(parent, layer):
        for el in parent:
            tag = el.tag.replace(NS, "")
            if tag == "defs":
                for clip in el:
                    total = Image.new("L", (size, size), 0)
                    for shape in clip:
                        total = ImageChops.lighter(total, coverage(shape, fill_only=True)[0])
                    clips[clip.get("id")] = total
            elif tag == "g":
                inner = draw_items(el, Image.new("RGBA", (size, size), (0, 0, 0, 0)))
                ref = el.get("clip-path")
                if ref:
                    r, g, b, a = inner.split()
                    inner = Image.merge("RGBA", (r, g, b, ImageChops.multiply(a, clips[ref[5:-1]])))
                # An eraser inside a group clears only inside the group in this stand-in.
                layer = Image.alpha_composite(layer, inner)
            elif tag in ("path", "circle"):
                fill_mask, stroke_mask = coverage(el)
                if fill_mask is not None:
                    layer = put(layer, fill_mask, el.get("fill"))
                if stroke_mask is not None:
                    value = el.get("stroke")
                    if el.get("stroke-dasharray") and (value == "currentColor" or not ROLES[value.lower()][0].startswith(("active-", "gap"))):
                        value = "#6f879c"  # the app draws dashed reference lines in the guide colour
                    layer = put(layer, stroke_mask, value)
        return layer

    big = draw_items(root, Image.new("RGBA", (size, size), (0, 0, 0, 0)))
    return big.convert("RGBa").resize((px, px), Image.BOX).convert("RGBA")


def contact_sheet(items, path, px=64, columns=10, dark=False, label=True):
    """Draw `items`, a list of (name, svg text, accent or None), in a labelled grid and save it as a PNG."""
    from PIL import Image, ImageDraw, ImageFont

    pad, text_h = 10, 22 if label else 0
    cell_w, cell_h = px + pad * 2 + (40 if label else 0), px + pad * 2 + text_h
    rows = (len(items) + columns - 1) // columns
    bg = (30, 37, 48) if dark else (244, 246, 248)
    sheet = Image.new("RGB", (cell_w * columns, cell_h * rows), bg)
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("arial.ttf", 10)
    except OSError:
        font = ImageFont.load_default()
    for i, (name, text, accent) in enumerate(items):
        x, y = (i % columns) * cell_w, (i // columns) * cell_h
        image = render(text, px, dark, accent)
        sheet.paste(image, (x + (cell_w - px) // 2, y + pad), image)
        if label:
            short = name.split("/")[-1]
            words, lines = short.split("_"), [""]
            for word in words:
                if len(lines[-1]) + len(word) > 16 and lines[-1]:
                    lines.append("")
                lines[-1] += ("_" if lines[-1] else "") + word
            for j, line in enumerate(lines[:2]):
                draw.text((x + cell_w / 2, y + pad + px + 3 + j * 10), line, fill=(200, 208, 218) if dark else (70, 80, 95), font=font, anchor="ma")
    sheet.save(path)
    return path
