#!/usr/bin/env python3
"""Repair Rust identifiers after applying the legacy display-name substitution."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]).resolve()
if not (root / "Cargo.toml").is_file():
    raise SystemExit("Expected the OneLauncher workspace root")
fixed = 0
for path in root.rglob("*.rs"):
    if any(part in {".git", "target", "vendor", "third_party"} for part in path.parts):
        continue
    try:
        source = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    # Keep Rust string literals as user-facing "Rem Client" text. Repair only
    # code and comments outside quoted strings, where spaces would break tokens.
    parts = re.split(r'("(?:\\.|[^"\\])*")', source)
    for index in range(0, len(parts), 2):
        parts[index] = parts[index].replace("Rem ClientApp", "RemClientApp").replace("Rem Client", "RemClient")
    updated = "".join(parts)
    if updated != source:
        path.write_text(updated, encoding="utf-8")
        fixed += 1
print(f"Repaired Rust identifiers in {fixed} files")
