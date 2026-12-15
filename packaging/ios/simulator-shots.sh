#!/usr/bin/env bash
# Start the simulator build of 3dfusion Studio on an iPad simulator and take screenshots.
#
# Usage: packaging/ios/simulator-shots.sh      (after packaging/ios/build.sh)
#
# It is the only place the app is actually started before it reaches a device, so it doubles as
# a smoke test: the pictures show whether the page loaded inside the shell. Writes PNGs to
# $DIST/screenshots. A 13-inch iPad is preferred: that is the size the App Store asks for.
set -euo pipefail
# shellcheck source=../env.sh
. "$(dirname "${BASH_SOURCE[0]}")/../env.sh"

APP="$ROOT/packaging/ios/build/derived/Build/Products/Release-iphonesimulator/FusionStudio.app"
[ -d "$APP" ] || { echo "error: $APP missing; run packaging/ios/build.sh first" >&2; exit 1; }
OUT="$DIST/screenshots"
mkdir -p "$OUT"

pick() { xcrun simctl list devices available | grep -E "$1" | head -1 | grep -oE '[0-9A-F]{8}(-[0-9A-F]{4}){3}-[0-9A-F]{12}' || true; }
UDID="$(pick 'iPad Pro 13-inch')"
[ -n "$UDID" ] || UDID="$(pick 'iPad Pro \(12.9-inch\)')"
[ -n "$UDID" ] || UDID="$(pick 'iPad')"
[ -n "$UDID" ] || { echo "error: no iPad simulator on this machine" >&2; xcrun simctl list devices available >&2; exit 1; }
xcrun simctl list devices available | grep "$UDID"

xcrun simctl boot "$UDID"
trap 'xcrun simctl shutdown "$UDID" || true' EXIT
xcrun simctl bootstatus "$UDID" -b
xcrun simctl install "$UDID" "$APP"
BUNDLE_ID="$(/usr/libexec/PlistBuddy -c 'Print CFBundleIdentifier' "$APP/Info.plist")"
xcrun simctl launch "$UDID" "$BUNDLE_ID"

# The app's wasm is several hundred MB: the first picture is expected to show the loading page.
shot() { sleep "$1"; xcrun simctl io "$UDID" screenshot "$OUT/$2.png"; }
shot 20 01-after-20s
shot 70 02-after-90s
shot 90 03-after-180s
# Whether the app is still running says more than a picture of a crashed app's home screen.
xcrun simctl spawn "$UDID" launchctl list | grep -i fusionstudio || echo "warning: the app is not running any more"
ls -lh "$OUT"
