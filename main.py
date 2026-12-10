#!/usr/bin/env python3
"""The Houseplant's Long Memory — one line from a neglected houseplant."""

import os

NOTE = "No need to rush \u2014 I still remember every Tuesday you meant to water me; my leaves keep the receipts."

def main():
    line = NOTE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
