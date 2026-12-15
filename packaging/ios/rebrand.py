#!/usr/bin/env python3
"""Give the app's own interface the 3dfusion Studio name and mark, before it is built.

Usage: python3 packaging/ios/rebrand.py [--check]

    --check   say what would change and change nothing

It rewrites source files in place, so run it on a checkout that is thrown away afterwards (the
iPad workflow's runner). Nothing it writes is meant to be committed: the fork's sources stay the
same as SolidCraft's, and a merge from upstream never meets these edits.

What it changes:
  * the messages (assets/locales, crates/ui-text/locales): "SolidCraft" in a message's text, in
    every language. Message ids are left alone, and so are the `links.` messages, which name
    SolidCraft's own Ko-fi and Discord and still lead there;
  * the name the application bar, the start-up window and the window titles draw;
  * the mark in the application bar (crates/look/src/glyphs.rs), which LICENSE-BRAND covers: a
    plain three-face block in this build's own colours;
  * the interface icons LICENSE-BRAND covers (the masters in crates/look/icons/design/svg, except
    those whose row in ATTRIBUTION.md or attribution/pending names another licence): each is
    replaced by this build's own drawing of the same name from packaging/ios/icons. The drawings
    are made by packaging/ios/tools/icons/make_icons.py.

Every edit names the text it expects. If upstream has moved it, the run fails and lists what was
not found, so a build can't quietly keep the old name.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OLD = "SolidCraft"
NEW = "3dfusion Studio"
# Messages that name the SolidCraft project itself, not this app.
KEEP_PREFIXES = ("links.",)

# (file, text expected exactly once, its replacement)
LITERALS = [
    ("crates/ui-egui/src/toolbar.rs", 'name: "SolidCraft",', f'name: "{NEW}",'),
    ("crates/ui-egui/src/view_windows.rs", 'Some("SolidCraft")', f'Some("{NEW}")'),
    ("crates/ui-egui/src/view_windows.rs", 'viewport("SolidCraft",', f'viewport("{NEW}",'),
    ("crates/ui-egui/src/view_window_drag.rs", '.with_title("SolidCraft")', f'.with_title("{NEW}")'),
    ("crates/ui-egui/src/starting.rs", '"SolidCraft", FontId::proportional', f'"{NEW}", FontId::proportional'),
    ("crates/ui-egui/src/documents.rs", 'None => "SolidCraft".into(),', f'None => "{NEW}".into(),'),
    (
        "crates/look/src/glyphs.rs",
        "brand_mark_styled(p, c, 20.0, solidcraft_theme::Tokens::get().logo, true);",
        "brand_mark_styled(p, c, 20.0, [Color32::from_rgb(255, 184, 82), Color32::from_rgb(255, 138, 31), Color32::from_rgb(214, 104, 0)], true);",
    ),
]

ICON_DIR = "crates/look/icons/design/svg"
OWN_ICONS = "packaging/ios/icons"
BRAND_LICENCE = "LICENSE-BRAND"


def brand_icons(root=ROOT):
    """The icon masters under the brand licence, as `family/name.svg`, sorted.

    A master is under it unless its attribution row names another licence
    (crates/look/icons/README.md), so a master with no row counts too.
    """
    other = set()
    tables = [root / "ATTRIBUTION.md", *sorted((root / "attribution/pending").glob("*.md"))]
    for table in tables:
        for line in table.read_text(encoding="utf-8").splitlines():
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if line.startswith("|") and cells[0].startswith(ICON_DIR + "/") and BRAND_LICENCE not in cells[-1]:
                other.add(cells[0][len(ICON_DIR) + 1 :])
    masters = sorted(path.relative_to(root / ICON_DIR).as_posix() for path in (root / ICON_DIR).glob("*/*.svg"))
    return [rel for rel in masters if rel not in other]


def own_icons(problems):
    """This build's drawing for every brand-licensed master, as {file: text}."""
    out = {}
    missing = []
    for rel in brand_icons():
        own = ROOT / OWN_ICONS / rel
        if not own.is_file():
            missing.append(rel)
            continue
        text = own.read_text(encoding="utf-8")
        if text == (ROOT / ICON_DIR / rel).read_text(encoding="utf-8"):
            problems.append(f"{OWN_ICONS}/{rel} is the same file as SolidCraft's: it has to be this build's own drawing")
            continue
        out[f"{ICON_DIR}/{rel}"] = text
    if missing:
        shown = ", ".join(missing[:12]) + (f" and {len(missing) - 12} more" if len(missing) > 12 else "")
        problems.append(
            f"{len(missing)} brand-licensed icons have no drawing in {OWN_ICONS} ({shown}): "
            "draw them in packaging/ios/tools/icons and run make_icons.py"
        )
    return out


MARK_FILE = "crates/look/src/glyphs.rs"
# The whole function that draws the mark, up to the item after it.
MARK_PATTERN = re.compile(r"fn brand_mark_styled\(.*?\n}\n(?=\n/// \[`Glyphs::cross`\])", re.S)
MARK = """fn brand_mark_styled(p: &egui::Painter, c: Pos2, height: f32, colours: [Color32; 3], edges: bool) {
    let s = height / 412.217;
    let m = |pts: &[(f32, f32)]| -> Vec<egui::Pos2> { pts.iter().map(|&(x, y)| pos2(c.x + (x - 178.5) * s, c.y + (y - 206.1) * s)).collect() };
    let face = |col: Color32, pts: &[(f32, f32)]| {
        p.add(egui::Shape::convex_polygon(m(pts), col, Stroke::NONE));
    };
    // A block seen from one corner: its top, left and right faces.
    let [light, mid, dark] = colours;
    face(light, &[(178.5, 6.0), (352.0, 106.0), (178.5, 206.1), (5.0, 106.0)]);
    face(mid, &[(5.0, 106.0), (178.5, 206.1), (178.5, 406.2), (5.0, 306.2)]);
    face(dark, &[(178.5, 206.1), (352.0, 106.0), (352.0, 306.2), (178.5, 406.2)]);
    if !edges {
        return;
    }
    // The seams between the faces, in the bar's colour, so they read as gaps.
    let edge = Stroke::new(10.0 * s, solidcraft_theme::Tokens::get().app_bar);
    p.add(egui::Shape::line(m(&[(5.0, 106.0), (178.5, 206.1), (352.0, 106.0)]), edge));
    p.add(egui::Shape::line(m(&[(178.5, 206.1), (178.5, 406.2)]), edge));
}
"""


LINKS_FILE = "crates/ui-egui/src/links.rs"
LINKS_PATTERN = re.compile(r"pub const LINKS: &\[Link\] = &\[\n.*?\n\];\n", re.S)


def rename_messages(node, key=""):
    """Returns `node` with the name replaced in its texts, and how many texts changed."""
    if isinstance(node, dict):
        changed = 0
        out = {}
        for k, v in node.items():
            out[k], n = rename_messages(v, k)
            changed += n
        return out, changed
    if isinstance(node, list):
        pairs = [rename_messages(v, key) for v in node]
        return [p[0] for p in pairs], sum(p[1] for p in pairs)
    if isinstance(node, str) and OLD in node and not key.startswith(KEEP_PREFIXES):
        return node.replace(OLD, NEW), 1
    return node, 0


def main():
    check = "--check" in sys.argv[1:]
    problems = []
    writes = {}

    def read(rel):
        return writes[rel] if rel in writes else (ROOT / rel).read_text(encoding="utf-8")

    messages = 0
    catalogs = 0
    folders = ["assets/locales", "assets/locales/pending", "crates/ui-text/locales"]
    for folder in folders:
        for path in sorted((ROOT / folder).glob("*.json")):
            rel = path.relative_to(ROOT).as_posix()
            text = path.read_text(encoding="utf-8")
            data, changed = rename_messages(json.loads(text))
            if changed:
                writes[rel] = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
                messages += changed
                catalogs += 1
    if not messages:
        problems.append(f'no message in {", ".join(folders)} names {OLD}')

    for rel, old, new in LITERALS:
        text = read(rel)
        found = text.count(old)
        if found != 1:
            problems.append(f"{rel}: expected `{old}` once, found it {found} times")
            continue
        writes[rel] = text.replace(old, new)

    text = read(MARK_FILE)
    text, found = MARK_PATTERN.subn(lambda _: MARK, text)
    if found != 1:
        problems.append(f"{MARK_FILE}: expected the function brand_mark_styled once, found it {found} times")
    else:
        writes[MARK_FILE] = text

    # The Donate and Discord links are SolidCraft's own (its maintainer's donation page and its
    # community): a renamed build must not send its users there. Every place that shows them
    # reads this one list, so emptying it removes the pills, the menu entries and the buttons.
    text = read(LINKS_FILE)
    text, found = LINKS_PATTERN.subn("pub const LINKS: &[Link] = &[];\n", text)
    if found != 1:
        problems.append(f"{LINKS_FILE}: expected the list LINKS once, found it {found} times")
    else:
        writes[LINKS_FILE] = text

    icons = own_icons(problems)
    writes.update(icons)

    if problems:
        print("error: SolidCraft's sources have moved; packaging/ios/rebrand.py needs updating:", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        return 1
    if not check:
        for rel, text in writes.items():
            (ROOT / rel).write_text(text, encoding="utf-8", newline="\n")
    verb = "would rename" if check else "renamed"
    print(f"{verb} {messages} messages in {catalogs} catalogs and {len(LITERALS) + 1} places in the code to {NEW}")
    verb = "would replace" if check else "replaced"
    print(f"{verb} all {len(icons)} brand-licensed interface icons with the drawings in {OWN_ICONS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
