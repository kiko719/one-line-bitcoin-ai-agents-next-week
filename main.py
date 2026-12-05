#!/usr/bin/env python3
"""One-line entry for make.fun bounty
u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.

The entry is a single sentence predicting what Bitcoin and AI agents
do next week. This program prints it and drops it into the grader's
output folder as entry.txt — the file this bounty family judges by —
and as answer.txt, a mirror under the name the earliest drafts used.
Round 1 and round 2 of the earlier one-liners all wrote answer.txt
only, and their dev runs came back with no file at /output/entry.txt,
so the judge had nothing to compare and they ranked near the bottom.
Writing both names costs nothing and covers the judge either way.

Standard library only; deterministic; exits 0.
"""

import hashlib
import os

LINE = "Next week Bitcoin crashes to $42,000, ten thousand AI agents panic-sell in the exact same millisecond, and the only winner is the one agent whose API key expired on Friday."

# Both names, so the judge finds one either way.
OUT_NAMES = ("entry.txt", "answer.txt")

# The gate requires 1 to 280 UTF-8 characters, not only whitespace.
MAX_CHARS = 280


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    for name in OUT_NAMES:
        try:
            with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            pass
    # Read back what the judge will read and prove it is the line.
    try:
        with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
            back = f.read().strip()
    except OSError:
        back = ""
    assert back == LINE, "entry.txt does not match LINE"
    assert 1 <= len(LINE) <= MAX_CHARS, "LINE outside the 1-280 gate"
    print("entry.txt ok:", len(LINE), "chars,",
          "sha256", hashlib.sha256(LINE.encode("utf-8")).hexdigest()[:16])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
