#!/usr/bin/env python3
"""Check the App Store Connect API key before Xcode uses it, and say what is wrong with it.

Usage: check-asc-key.py <key.p8>      with ASC_KEY_ID, ASC_ISSUER_ID and APPLE_TEAM_ID set

Xcode only reports "Communication with Apple failed (401)", which does not say whether the key
file, the Key ID or the Issuer ID is the wrong one. This checks the shape of each value and then
asks Apple directly. It prints lengths and verdicts, never a value.
"""
import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request


def b64(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=")


def raw_signature(der):
    """An ECDSA signature as r||s (what a JWT wants) from the DER that openssl writes."""
    def integer(at):
        if der[at] != 0x02:
            raise ValueError("not a DER integer")
        size = der[at + 1]
        value = der[at + 2 : at + 2 + size].lstrip(b"\x00")
        return value.rjust(32, b"\x00"), at + 2 + size

    at = 2 if der[1] < 0x80 else 2 + (der[1] & 0x7F)
    r, at = integer(at)
    s, _ = integer(at)
    return r + s


def main():
    key_path = sys.argv[1]
    key_id = os.environ.get("ASC_KEY_ID", "")
    issuer = os.environ.get("ASC_ISSUER_ID", "")
    team = os.environ.get("APPLE_TEAM_ID", "")
    problems = []

    if not re.fullmatch(r"[A-Z0-9]{10}", key_id):
        problems.append(f"ASC_KEY_ID should be 10 capital letters and digits; it is {len(key_id)} characters"
                        + (" with spaces or line breaks" if key_id != key_id.strip() else ""))
    if not re.fullmatch(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", issuer):
        problems.append(f"ASC_ISSUER_ID should look like 12345678-abcd-abcd-abcd-1234567890ab (36 characters); it is {len(issuer)} characters"
                        + (" with spaces or line breaks" if issuer != issuer.strip() else ""))
    if not re.fullmatch(r"[A-Z0-9]{10}", team):
        problems.append(f"APPLE_TEAM_ID should be 10 capital letters and digits; it is {len(team)} characters")

    text = open(key_path, encoding="utf-8", errors="replace").read()
    if "BEGIN PRIVATE KEY" not in text or "END PRIVATE KEY" not in text:
        problems.append(f"ASC_KEY_P8 has no BEGIN/END PRIVATE KEY lines ({len(text)} characters, {text.count(chr(10))} lines): paste the whole .p8 file")
    parsed = subprocess.run(["openssl", "pkey", "-in", key_path, "-noout"], capture_output=True, text=True)
    if parsed.returncode != 0:
        problems.append("ASC_KEY_P8 is not a readable private key (openssl could not parse it): paste the .p8 file's contents unchanged")

    if problems:
        print("error: the signing secrets are not in the expected form:", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        return 1

    now = int(time.time())
    head = b64(json.dumps({"alg": "ES256", "kid": key_id, "typ": "JWT"}).encode())
    body = b64(json.dumps({"iss": issuer, "iat": now, "exp": now + 600, "aud": "appstoreconnect-v1"}).encode())
    signing_input = head + b"." + body
    signed = subprocess.run(["openssl", "dgst", "-sha256", "-sign", key_path], input=signing_input, capture_output=True)
    if signed.returncode != 0:
        print("error: openssl could not sign with ASC_KEY_P8", file=sys.stderr)
        return 1
    token = (signing_input + b"." + b64(raw_signature(signed.stdout))).decode()

    request = urllib.request.Request("https://api.appstoreconnect.apple.com/v1/apps?limit=1", headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            print(f"the API key works: Apple answered {response.status}")
            return 0
    except urllib.error.HTTPError as error:
        detail = ""
        try:
            first = json.loads(error.read().decode())["errors"][0]
            detail = f': {first.get("code")}: {first.get("detail")}'
        except Exception:
            pass
        print(f"error: Apple refused the API key with {error.code}{detail}", file=sys.stderr)
        if error.code == 401:
            print("  the three values have the right form but do not belong together: check that ASC_KEY_ID and"
                  " ASC_ISSUER_ID are from the same row and page as the downloaded .p8 file, that it is a Team key"
                  " (not an Individual key), and that the key has not been revoked", file=sys.stderr)
        if error.code == 403:
            print("  the key is valid but may not do this: it needs the Admin role, and the team's agreements must be accepted", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
