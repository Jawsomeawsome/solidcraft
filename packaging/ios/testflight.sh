#!/usr/bin/env bash
# Sign 3dfusion Studio for iPad and upload it to TestFlight.
#
# Usage: packaging/ios/testflight.sh      (after packaging/ios/build.sh, which makes the project)
#
# Signing is Xcode's own automatic signing, done with an App Store Connect API key, so no
# certificate or profile is kept anywhere: Xcode asks Apple for them as it exports. Needs:
#   APPLE_TEAM_ID    the Apple Developer team that owns the bundle identifier build.sh was given
#   ASC_KEY_ID       the API key's Key ID
#   ASC_ISSUER_ID    the Issuer ID shown above the keys list
#   ASC_KEY_P8       the contents of the key's .p8 file
# The key needs the Admin role: lower roles cannot create the signing certificate.
set -euo pipefail
# shellcheck source=../env.sh
. "$(dirname "${BASH_SOURCE[0]}")/../env.sh"

IOS="$ROOT/packaging/ios"
WORK="$IOS/build"
: "${APPLE_TEAM_ID:?APPLE_TEAM_ID is not set}"
: "${ASC_KEY_ID:?ASC_KEY_ID is not set}"
: "${ASC_ISSUER_ID:?ASC_ISSUER_ID is not set}"
: "${ASC_KEY_P8:?ASC_KEY_P8 is not set}"
[ -d "$IOS/FusionStudio.xcodeproj" ] || { echo "error: run packaging/ios/build.sh first" >&2; exit 1; }

# The key file lives outside the checkout and is removed when the script ends, however it ends.
KEYS="$(mktemp -d)"
trap 'rm -rf "$KEYS"' EXIT
KEY="$KEYS/AuthKey_$ASC_KEY_ID.p8"
(umask 077 && printf '%s\n' "$ASC_KEY_P8" > "$KEY")
# Xcode only says "Communication with Apple failed (401)": this says which value is wrong.
python3 "$IOS/tools/check-asc-key.py" "$KEY"
AUTH=(-allowProvisioningUpdates -authenticationKeyPath "$KEY"
  -authenticationKeyID "$ASC_KEY_ID" -authenticationKeyIssuerID "$ASC_ISSUER_ID")

# The archive is left unsigned: signing it here makes Xcode ask for a development profile, which
# needs a registered device the team may not have. The export below signs it for the App Store,
# where Apple makes the distribution certificate and profile and no device is involved.
ARCHIVE="$WORK/FusionStudio.xcarchive"
rm -rf "$ARCHIVE" "$WORK/export"
xcodebuild -project "$IOS/FusionStudio.xcodeproj" -scheme FusionStudio -configuration Release \
  -destination "generic/platform=iOS" -derivedDataPath "$WORK/derived-signed" -archivePath "$ARCHIVE" \
  DEVELOPMENT_TEAM="$APPLE_TEAM_ID" CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY="" archive

cat > "$WORK/export-options.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>method</key><string>app-store-connect</string>
  <key>destination</key><string>upload</string>
  <key>teamID</key><string>$APPLE_TEAM_ID</string>
  <key>signingStyle</key><string>automatic</string>
  <key>manageAppVersionAndBuildNumber</key><true/>
</dict>
</plist>
PLIST
xcodebuild -exportArchive -archivePath "$ARCHIVE" -exportOptionsPlist "$WORK/export-options.plist" \
  -exportPath "$WORK/export" "${AUTH[@]}"
echo "uploaded: the build appears in App Store Connect, under TestFlight, once Apple has processed it"
