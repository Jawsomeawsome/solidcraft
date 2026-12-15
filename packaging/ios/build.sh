#!/usr/bin/env bash
# Build 3dfusion Studio for iPad: the browser build inside a native shell (packaging/ios/Sources).
#
# Usage: packaging/ios/build.sh [--skip-web]
#
#   --skip-web   use the browser build already in dist/web
#
# Needs macOS with Xcode, XcodeGen (brew install xcodegen) and, without --skip-web, trunk and the
# wasm32-unknown-unknown target. Writes to $DIST (dist/release):
#   3dfusion-studio-ipad-<version>-simulator.zip   the app for the iPad simulator
#   3dfusion-studio-ipad-<version>-unsigned.ipa    the app for an iPad, not signed: it installs only
#                                                  after signing (Xcode, TestFlight or a sideloading tool)
#
# STUDIO_BUNDLE_ID sets the bundle identifier (it must belong to the Apple account that signs).
set -euo pipefail
# shellcheck source=../env.sh
. "$(dirname "${BASH_SOURCE[0]}")/../env.sh"

IOS="$ROOT/packaging/ios"
WORK="$IOS/build"
SITE="$ROOT/dist/web"
# The browser build without anonymous usage statistics: those report to SolidCraft's own service.
WEB_FEATURES="profile,mesh-convert,cadir,solidcore"

if [ "${1:-}" != "--skip-web" ]; then
  command -v trunk >/dev/null || { echo "error: trunk not found (cargo install trunk --locked)" >&2; exit 1; }
  # The name and mark inside the app. It edits the sources in place, so it is asked for:
  # afterwards `git checkout -- assets crates` puts them back.
  if [ "${STUDIO_REBRAND:-0}" = 1 ]; then python3 "$IOS/rebrand.py"; else warn "STUDIO_REBRAND=1 not set: the interface keeps the SolidCraft name and mark"; fi
  (cd "$ROOT/apps/solidcraft-web" && trunk build --release --public-url ./ --no-default-features --features "$WEB_FEATURES")
fi
[ -f "$SITE/index.html" ] || { echo "error: $SITE/index.html missing; run without --skip-web" >&2; exit 1; }
command -v xcodegen >/dev/null || { echo "error: xcodegen not found (brew install xcodegen)" >&2; exit 1; }

rm -rf "$WORK"
mkdir -p "$WORK/web"
cp -R "$SITE/." "$WORK/web/"
bash "$IOS/brand.sh" "$WORK/web"
# The licences travel with the app (MIT and Apache-2.0 both ask for it).
mkdir -p "$WORK/web/licences"
copy_docs "$WORK/web/licences"
rm -f "$WORK/web/licences/README.md"

export STUDIO_VERSION="$VERSION"
export STUDIO_BUILD="${STUDIO_BUILD:-${GITHUB_RUN_NUMBER:-1}}"
export STUDIO_BUNDLE_ID="${STUDIO_BUNDLE_ID:-com.example.fusionstudio}"
(cd "$IOS" && xcodegen generate --spec project.yml)

build() { # <sdk> <destination>
  xcodebuild -project "$IOS/FusionStudio.xcodeproj" -scheme FusionStudio -configuration Release \
    -sdk "$1" -destination "$2" -derivedDataPath "$WORK/derived" \
    CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY="" build
}
build iphonesimulator "generic/platform=iOS Simulator"
build iphoneos "generic/platform=iOS"

PRODUCTS="$WORK/derived/Build/Products"
NAME="3dfusion-studio-ipad-$VERSION"
for app in "$PRODUCTS/Release-iphonesimulator/FusionStudio.app" "$PRODUCTS/Release-iphoneos/FusionStudio.app"; do
  [ -f "$app/web/index.html" ] || { echo "error: $app has no web/index.html" >&2; exit 1; }
done

rm -f "$DIST/$NAME-simulator.zip" "$DIST/$NAME-unsigned.ipa"
(cd "$PRODUCTS/Release-iphonesimulator" && zip -qry "$DIST/$NAME-simulator.zip" FusionStudio.app)
rm -rf "$WORK/ipa"
mkdir -p "$WORK/ipa/Payload"
cp -R "$PRODUCTS/Release-iphoneos/FusionStudio.app" "$WORK/ipa/Payload/"
(cd "$WORK/ipa" && zip -qry "$DIST/$NAME-unsigned.ipa" Payload)
ls -lh "$DIST/$NAME-simulator.zip" "$DIST/$NAME-unsigned.ipa"
