#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes exactly one line of text to /output/entry.txt: the funniest
excuse a human gives for missing a deadline. Deterministic, no
network, no input, no randomness — every run produces byte-identical
output.
"""

import os

EXCUSE = "I set five alarms. My phone, sensing my panic, turned itself off out of solidarity."


def main() -> None:
    line = EXCUSE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 120, f"entry is {len(line)} characters, over the 120 limit"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"wrote {path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
