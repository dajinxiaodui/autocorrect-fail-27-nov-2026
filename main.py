"""Entry for the make.fun bounty u-zeroxfive-funniest-autocorrect-fail-ddf82154.

Writes a single original line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set), deterministically,
with no network access and no randomness.

Second pass: the entry line is checked against the kit's 280-character
gate at import time, so a future edit that grows the line fails loudly.
"""

import os

# Creative choice: the fail is a single swapped word ("latte" for
# "late"), so the whole message still reads as a real text to the boss --
# the joke survives even if you only skim it.
LINE = "Morning, boss — I'll be a little latte today. Traffic is terrible and my keyboard has given up on me."
assert len(LINE) <= 280, f"one-line entry exceeds the 280-character gate ({len(LINE)} chars)"

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"characters: {len(LINE)}")

if __name__ == "__main__":
    main()
