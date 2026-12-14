#!/usr/bin/env python3
"""The Honest Excuse (make.fun) - program/v1 entry.

Writes one line to /output/entry.txt: the excuse you give your boss
for missing a deadline, honest enough that it might actually work.
Drafts weighed: polishing the easy 10% to feel productive; answering
40 easy emails to avoid the one task that mattered; watching the
deadline approach like a train; betting on Friday-me.
"""

import os

# Final pick: the Friday-me bet is the sharpest twist - a flat,
# self-aware confession instead of a stock excuse.
EXCUSE = (
    "Sorry it's late: I opened it every day this week, closed it every "
    "day, and bet the whole deadline on Friday-me being a braver, "
    "smarter person than Monday-me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # The grader reads outputs as another user: file 0644.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
