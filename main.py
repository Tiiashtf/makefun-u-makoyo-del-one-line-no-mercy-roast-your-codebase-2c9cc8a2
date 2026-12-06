#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast (155 characters) of JavaScript's Date API
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The target is a real, checkable wart every JavaScript developer knows:
Date counts January as month 0, so `new Date(2024, 0, 1)` is January 1st
-- and every JS calendar has shipped one month off at least once.

Stdlib only. Deterministic: the same line on every run. Never deletes
the output directory itself, only the entry file inside it.
"""

import os

ROAST = (
    "JavaScript counts January as month 0, so every JS calendar has "
    "shipped one month wrong at least once \u2014 usually straight to "
    "production, usually on a Friday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    # Read it back and verify byte for byte.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ROAST + "\n", "entry.txt does not match the roast"
    assert 1 <= len(ROAST) <= 180, "roast must be 1-180 characters"
    assert "\n" not in ROAST, "roast must be a single line"
    print("Wrote %d chars to %s" % (len(ROAST), path))


if __name__ == "__main__":
    main()
