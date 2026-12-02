#!/usr/bin/env python3
"""Entry generator: Drama Queen Houseplant.

The line is the houseplant's own accusation: its owner named it,
potted it, took it in -- and then left it to die of thirst while a
full watering can sat right beside it. Betrayal first, doom second,
and the turn at the end (the can was full all along) is the joke.

Writes the exact entry text to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, no clock, no local
module imports, no Pillow, no fonts. Deterministic.
"""

import os

ENTRY = "You named me, potted me, and then left me to die of thirst beside a full watering can."

# Output path: honour the harness-provided directory when present, so
# the kit runner and the grading sandbox both receive entry.txt in
# the directory they read; fall back to /output for a local run.
OUTPUT_FILE = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    # Gate: entry must be a single line of 1-140 chars, no trailing
    # newline. Length is checked before any file is written so a
    # bad entry fails loudly instead of producing bad output.
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be a single clean line")
    # Judge criterion: one line, one sentence -- no second sentence
    # doing the work for it.
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
