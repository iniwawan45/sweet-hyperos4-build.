#!/usr/bin/env python3
"""Validate the Sweet HyperOS source lock without downloading or executing sources."""
import json
import re
import sys
from pathlib import Path

MANIFEST = Path("sources.lock.json")
REQUIRED = {
    "hyperos4_base": ("url", "version", "sha256", "license_or_permission", "verified_by"),
    "donor": ("url", "version", "sha256", "license_or_permission", "verified_by"),
    "device_tree": ("url", "ref", "commit", "license"),
    "kernel": ("url", "ref", "commit", "license"),
    "vendor": ("url", "ref", "commit", "license"),
    "common": ("url", "ref", "commit", "license"),
}
SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")
COMMIT = re.compile(r"^[0-9a-fA-F]{40}$")

def main() -> int:
    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("HOLD: sources.lock.json is missing.")
        return 1
    except (json.JSONDecodeError, OSError) as exc:
        print(f"ERROR: cannot read valid JSON manifest: {exc}")
        return 1

    target = data.get("target", {})
    expected = {"device": "sweet", "region": "ID", "firmware": "V14.0.2.0.TKFIDXM", "android_target": 17, "rom_target": "HyperOS 4"}
    mismatches = [f"target.{key} must equal {value!r}" for key, value in expected.items() if target.get(key) != value]
    missing = []
    sources = data.get("sources", {})
    for name, fields in REQUIRED.items():
        entry = sources.get(name, {})
        for field in fields:
            value = entry.get(field)
            if not isinstance(value, str) or not value.strip():
                missing.append(f"sources.{name}.{field}")
        if name in ("hyperos4_base", "donor"):
            digest = entry.get("sha256", "")
            if digest and not SHA256.fullmatch(digest):
                mismatches.append(f"sources.{name}.sha256 must be 64 hexadecimal characters")
        else:
            commit = entry.get("commit", "")
            if commit and not COMMIT.fullmatch(commit):
                mismatches.append(f"sources.{name}.commit must be a full 40-character Git commit SHA")

    if mismatches:
        print("ERROR: manifest has invalid target or field formats:")
        for item in mismatches:
            print(f" - {item}")
        return 1
    if missing:
        print("HOLD: source manifest is incomplete; no build is authorized.")
        print("Missing verified fields:")
        for item in missing:
            print(f" - {item}")
        # A HOLD must fail CI; otherwise GitHub Actions can show a misleading
        # green check for a project that is not build-ready.
        return 2

    print("Manifest fields are populated. This is NOT proof of compatibility or permission.")
    print("Manual checksum, provenance, license, device compatibility, and safety review is still required.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
