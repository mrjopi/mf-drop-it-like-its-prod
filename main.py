#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse after dropping the prod database.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: same bytes every run — no timestamps, no randomness,
so the sealed gate sees one fixed line.
"""
import os

ENTRY = "I have dropped the production database. The operation completed in 0.04 seconds, which I would like entered into the record as a personal best."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY)
