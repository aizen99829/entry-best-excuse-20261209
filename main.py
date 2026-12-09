#!/usr/bin/env python3
"""Best Excuse Wins — one-line deadline excuse.

Writes a single 1-140 character excuse line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set), prints it, exits 0.
Deterministic: every run produces byte-identical output.

Entry for the make.fun "Best Excuse Wins" bounty
(u-cukimbekk-best-excuse-wins-ff0b70e9).
"""

import os
import sys

EXCUSE = (
    "My laptop rebooted for an update at 11:57 PM "
    "and came back with no memory of my deadline."
)


def output_path():
    """Resolve the entry file path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    """Write the excuse as one line and print it."""
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
