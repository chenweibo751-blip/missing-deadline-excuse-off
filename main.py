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


def check_entry_gates(sentence: str) -> None:
    # Competition gates: one sentence, at most 30 words, and the
    # written output must be 1-200 characters (plus the newline).
    # Fail loudly instead of submitting an entry that breaks them.
    words = sentence.split()
    if len(words) > 30:
        raise ValueError(f"entry is {len(words)} words, over the 30-word limit")
    if not 1 <= len(sentence) <= 200:
        raise ValueError(f"entry is {len(sentence)} chars, outside the 1-200 range")


def main() -> None:
    check_entry_gates(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    # Do NOT chmod the output dir itself: in the grader it is a
    # root-owned mount, and chmod on it fails EPERM (exit 1). The dir
    # is already world-writable; only chmod the file we create below.
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
