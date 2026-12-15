#!/usr/bin/env bash
# Put the 3dfusion Studio name and artwork on a copy of the browser build.
#
# Usage: packaging/ios/brand.sh <site-dir>
#
# The SolidCraft name, logo and app icon may not be used on a renamed build given to other people
# (LICENSE-BRAND), so the page title, the loading logo, the install name and the page's icons are
# replaced here, after the build, and the upstream sources stay as they are. It fails when a
# replacement no longer matches, so an upstream change can't leave the old name in place unnoticed.
#
# Not covered: the name inside the app's own text (menus, About, messages) and the interface icon
# artwork, which LICENSE-BRAND also covers. See packaging/ios/README.md.
set -euo pipefail

SITE="${1:?usage: brand.sh <site-dir>}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NAME="3dfusion Studio"
ICON="$HERE/Assets.xcassets/AppIcon.appiconset/icon-1024.png"

[ -f "$SITE/index.html" ] || { echo "error: $SITE/index.html missing" >&2; exit 1; }
[ -f "$ICON" ] || { echo "error: $ICON missing (node packaging/ios/tools/make-icon.mjs)" >&2; exit 1; }

# The page: its title and loading text; no link-preview or search metadata that points at SolidCraft.
NAME="$NAME" perl -0pi -e '
  s{<title>SolidCraft</title>}{<title>$ENV{NAME}</title>};
  s{Loading SolidCraft}{Loading $ENV{NAME}};
  s{^\s*<meta (?:name="(?:description|twitter:[a-z:]+)"|property="og:[a-z:_]+")[^>]*>\r?\n}{}mg;
  s{^\s*<link rel="canonical"[^>]*>\r?\n}{}mg;
' "$SITE/index.html"
grep -q "<title>$NAME</title>" "$SITE/index.html" || { echo "error: the page title was not replaced" >&2; exit 1; }
if grep -qi 'solidcraft\.io\|content="[^"]*SolidCraft' "$SITE/index.html"; then
  echo "error: $SITE/index.html still names SolidCraft in its metadata" >&2
  exit 1
fi

# The install manifest.
if [ -f "$SITE/manifest.webmanifest" ]; then
  NAME="$NAME" perl -0pi -e '
    s{"name":\s*"SolidCraft"}{"name": "$ENV{NAME}"};
    s{"short_name":\s*"SolidCraft"}{"short_name": "$ENV{NAME}"};
    s{"description":\s*"[^"]*"}{"description": "Parametric 3D CAD."};
  ' "$SITE/manifest.webmanifest"
  grep -q "\"name\": \"$NAME\"" "$SITE/manifest.webmanifest" || { echo "error: the manifest name was not replaced" >&2; exit 1; }
fi

# The loading logo and the page's icons.
[ -f "$SITE/loading-logo.svg" ] || { echo "error: $SITE/loading-logo.svg missing" >&2; exit 1; }
cp "$HERE/brand/loading-logo.svg" "$SITE/loading-logo.svg"
if [ -d "$SITE/icons" ]; then
  find "$SITE/icons" -name '*.png' | while read -r png; do
    size="$(basename "$(dirname "$png")")"
    if command -v sips >/dev/null; then
      sips -z "${size%x*}" "${size%x*}" "$ICON" --out "$png" >/dev/null
    else
      # Off macOS (a local try-out): the full-size icon, which a browser scales itself.
      cp "$ICON" "$png"
    fi
  done
fi

# The offline worker belongs to the hosted site; the iPad app serves these files from its bundle.
rm -f "$SITE/sw.js"

echo "branded $SITE as $NAME"
