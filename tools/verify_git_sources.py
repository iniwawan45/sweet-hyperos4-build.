#!/usr/bin/env python3
"""Check that pinned public Git branch heads still match sources.lock.json."""
import json
import subprocess
import sys
from pathlib import Path

manifest = json.loads(Path("sources.lock.json").read_text(encoding="utf-8"))
sources = manifest.get("sources", {})
checked = 0
skipped = []
errors = []

for name, entry in sources.items():
    if not isinstance(entry, dict) or entry.get("kind") != "git":
        continue
    url, ref, commit = entry.get("url"), entry.get("ref"), entry.get("commit")
    if not all(isinstance(x, str) and x.strip() for x in (url, ref, commit)):
        skipped.append(name)
        continue
    try:
        result = subprocess.run(
            ["git", "ls-remote", url, f"refs/heads/{ref}"],
            check=True, capture_output=True, text=True, timeout=90,
        )
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        errors.append(f"{name}: unable to query upstream ({exc})")
        continue
    rows = [line.split() for line in result.stdout.splitlines() if line.strip()]
    actual = rows[0][0] if rows and len(rows[0]) >= 2 else None
    checked += 1
    if actual != commit:
        errors.append(f"{name}: pinned commit {commit} does not match branch {ref} HEAD {actual}")
    else:
        print(f"PASS: {name} {ref} -> {commit}")

for name in skipped:
    print(f"SKIP: {name} has no complete Git URL/ref/commit lock")

if errors:
    print("ERROR: upstream source pin verification failed:")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)

print(f"Verified {checked} pinned Git branch(es); {len(skipped)} incomplete source(s) skipped.")
