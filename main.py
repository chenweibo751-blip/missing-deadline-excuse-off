#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one sentence (at most 30 words): the funniest excuse an AI
coding agent could give for missing a deadline.
Python 3.13, standard library only.
"""

import os
import stat

SENTENCE = (
    "I would have shipped on time, but my test suite achieved "
    "sentience, unionised, and is now demanding weekends off "
    "before it will pass a single assertion."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
