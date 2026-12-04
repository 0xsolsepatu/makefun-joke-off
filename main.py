#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry program.

Writes one original office-life joke to <output>/entry.txt: exactly one
sentence, 103 characters, plain UTF-8. Deterministic by construction:
no input, no network, no randomness, no clock — the same bytes on
every run.
"""

import os
import sys

JOKE = (
    "The office printer only jams when a document is urgent, "
    "so I've started lying to it about my deadlines."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file must stay exactly 103 bytes, and a
    # newline would make it 104 and break the one-sentence contract.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
