#!/usr/bin/env python3
"""Draws 3dfusion Studio's own interface icons into packaging/ios/icons.

Usage: python3 packaging/ios/tools/icons/make_icons.py [options]

    (no option)        draw every icon, check each one, write packaging/ios/icons, and fail if a
                       brand-licensed SolidCraft icon has no drawing here
    --check            the same checks, writing nothing
    --sheet FILE.png   also draw a contact sheet of the icons (needs Pillow)
    --dark             the contact sheet in the dark theme
    --only NAME        limit the contact sheet to one drawing module (e.g. draw_flat) or to names
                       containing NAME; may be repeated
    --px N             icon size on the contact sheet (default 64)
    --allow-missing    do not fail on icons that are not drawn yet (while working on a batch)

The drawings live in the draw_*.py files beside this one, one function per icon, built from the
shapes in lib.py. `packaging/ios/rebrand.py` copies the written SVGs over SolidCraft's at build time.
"""
import importlib
import pathlib
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = ROOT / "packaging/ios/icons"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "packaging/ios"))

import lib  # noqa: E402
import rebrand  # noqa: E402
import render  # noqa: E402


def accents():
    """The accent the app gives an icon by default, for previews: {id: accent}."""
    palette = tomllib.loads((ROOT / "crates/color/inputs/palette.toml").read_text(encoding="utf-8"))
    return {name: accent for accent, names in palette.get("icon-accents", {}).items() for name in names}


def main():
    args = sys.argv[1:]

    def option(flag, default=None, many=False):
        values = [args[i + 1] for i, a in enumerate(args) if a == flag and i + 1 < len(args)]
        return values if many else (values[-1] if values else default)

    modules = {}
    problems = []
    for path in sorted(HERE.glob("draw_*.py")):
        before = set(lib.REGISTRY)
        try:
            importlib.import_module(path.stem)
        except Exception as e:  # one broken file must not hide the others
            problems.append(f"{path.name}: cannot be loaded: {type(e).__name__}: {e}")
        modules[path.stem] = set(lib.REGISTRY) - before

    wanted = [rel[:-4] for rel in rebrand.brand_icons()]
    drawn = {}
    for name, fn in sorted(lib.REGISTRY.items()):
        ic = lib.Icon(name)
        try:
            fn(ic)
            text = ic.svg()
        except Exception as e:  # a drawing bug: report it with the icon's name and go on
            problems.append(f"{name}: {type(e).__name__}: {e}")
            continue
        for reason in render.check(text, ic.family, ic.id):
            problems.append(f"{name}: {reason}")
        drawn[name] = text
    for name in sorted(set(drawn) - set(wanted)):
        problems.append(f"{name}: not a brand-licensed SolidCraft icon (wrong family or id?)")
    missing = [name for name in wanted if name not in drawn]
    small_without_master = [name for name in drawn if name.startswith("small/") and not any(f"{fam}/{name[6:]}" in wanted for fam in ("model", "flat", "workspace"))]
    for name in small_without_master:
        problems.append(f"{name}: small variant without a master")
    texts = {}
    for name, text in drawn.items():
        texts.setdefault(text.split("</title>")[1], []).append(name)
    for same in texts.values():
        if len(same) > 1:
            problems.append(f"identical drawings: {', '.join(same)}")
    if missing and "--allow-missing" not in args:
        problems.append(f"{len(missing)} icons are not drawn: {' '.join(missing)}")

    sheet = option("--sheet")
    if sheet:
        only = option("--only", many=True)
        accent = accents()
        names = [
            name
            for name in sorted(drawn)
            if not only or any(name in modules.get(o, ()) or o in name for o in only)
        ]
        items = [(name, drawn[name], accent.get(name.split("/")[1]) if name.startswith(("model/", "small/")) else None) for name in names]
        items = [(name, text, a if a in render.ACCENTS else None) for name, text, a in items]
        pathlib.Path(sheet).parent.mkdir(parents=True, exist_ok=True)
        render.contact_sheet(items, sheet, px=int(option("--px", "64")), dark="--dark" in args)
        print(f"contact sheet of {len(items)} icons: {sheet}")

    if problems:
        print(f"{len(problems)} problems:", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        return 1
    if "--check" not in args and "--allow-missing" not in args:
        stale = {path.relative_to(OUT).as_posix() for path in OUT.glob("*/*.svg")} - {name + ".svg" for name in drawn}
        for rel in stale:
            (OUT / rel).unlink()
        for name, text in drawn.items():
            path = OUT / (name + ".svg")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(drawn)} icons drawn and checked, {len(missing)} of {len(wanted)} brand-licensed icons still to draw")
    return 0


if __name__ == "__main__":
    sys.exit(main())
