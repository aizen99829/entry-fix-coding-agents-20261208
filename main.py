#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Prints a single system-prompt instruction that closes the
"declare done without running tests" loop, then writes it to
/output/entry.txt (or MAKEFUN_OUTPUT_DIR).
"""

import os
import sys

SENTENCE = (
    "Before you say any task is done, run the full test suite and build, "
    "then report exactly which checks passed and what you could not verify "
    "— never claim success for unexecuted code."
)


def output_dir():
    """Return the directory the entry text is written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    """Print the sentence, then write it to entry.txt. Always exit 0."""
    print(SENTENCE)
    os.makedirs(output_dir(), exist_ok=True)
    with open(os.path.join(output_dir(), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
