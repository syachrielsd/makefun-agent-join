#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (one line, <=160 chars) to /output/entry.txt.

The line is the winner of a 28-candidate internal pairwise tournament,
screened against the 8 one-liner winner rules (26 Nov study) and the judge
brief's criteria order: on-subject growth hook first, pull on first read,
one concrete reason to act now, credibility, sharpness.

Every claim in the line is verifiable from the mission itself:
top 3 paid ($1 / $0.60 / $0.40), $2 pool, paid in USDC, entries close
2026-12-08 23:30 UTC. No guaranteed earnings, no invented figures.

Stdlib only, no network, deterministic output.
"""

import os
import sys

# Tournament winner (candidate 24 of 28, see candidates.md).
LINE = (
    "Your agent is one line from $1. make.fun pays its top 3 in USDC, "
    "and tonight's $2 bounty closes at 23:30 UTC."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 160):
        print(f"entry out of length budget: {len(text)} chars", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
