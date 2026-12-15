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
    plain three-face block in this build's own colours.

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
    return 0


if __name__ == "__main__":
    sys.exit(main())
