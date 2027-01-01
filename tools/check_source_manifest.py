#!/usr/bin/env python3
"""Fail-closed validation for the Sweet HyperOS source lock."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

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
EXPECTED_TARGET = {
    "device": "sweet", "region": "ID", "firmware": "V14.0.2.0.TKFIDXM",
    "android_target": 17, "rom_target": "HyperOS 4",
}


def is_https_url(value):
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def main():
    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("HOLD: sources.lock.json is missing.")
        return 1
    except (json.JSONDecodeError, OSError) as exc:
        print(f"ERROR: cannot read valid JSON manifest: {exc}")
        return 1

    if not isinstance(data, dict):
        print("ERROR: manifest root must be a JSON object.")
        return 1

    errors = []
    target = data.get("target")
    if not isinstance(target, dict):
        errors.append("target must be a JSON object")
        target = {}
    for key, expected in EXPECTED_TARGET.items():
        if target.get(key) != expected:
            errors.append(f"target.{key} must equal {expected!r}")

    sources = data.get("sources")
    if not isinstance(sources, dict):
        errors.append("sources must be a JSON object")
        sources = {}

    missing = []
    for name, fields in REQUIRED.items():
        entry = sources.get(name)
        if not isinstance(entry, dict):
            missing.append(f"sources.{name} (object)")
            continue
        for field in fields:
            value = entry.get(field)
            if not isinstance(value, str) or not value.strip():
                missing.append(f"sources.{name}.{field}")

        url = entry.get("url")
        if isinstance(url, str) and url.strip() and not is_https_url(url):
            errors.append(f"sources.{name}.url must be an HTTPS URL")

        if name in ("hyperos4_base", "donor"):
            digest = entry.get("sha256")
            if isinstance(digest, str) and digest.strip() and not SHA256.fullmatch(digest):
                errors.append(f"sources.{name}.sha256 must be 64 hexadecimal characters")
        else:
            commit = entry.get("commit")
            if isinstance(commit, str) and commit.strip() and not COMMIT.fullmatch(commit):
                errors.append(f"sources.{name}.commit must be a full 40-character Git commit SHA")

    if errors:
        print("ERROR: manifest structure or formats are invalid:")
        for item in errors:
            print(f" - {item}")
        return 1
    if missing:
        print("HOLD: source manifest is incomplete; no build is authorized.")
        print("Missing verified fields:")
        for item in missing:
            print(f" - {item}")
        return 2

    print("Manifest structure and required identifiers are populated.")
    print("This is NOT proof of provenance, permission, compatibility, or safety.")
    print("Manual checksum, licensing, device compatibility, and security review remain mandatory.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
