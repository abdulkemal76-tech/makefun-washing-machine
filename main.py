#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Entry for the make.fun bounty
u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.

One short first-person line from the washing machine: smug about the sock
count, and the missing sock sends postcards from the lint trap. The program
writes exactly that line to /output/entry.txt.
"""

import os

ENTRY = (
    "I counted forty-one socks, Rina. Forty came back. "
    "The missing one sends postcards from the lint trap."
)

OUTPUT_PATH = "/output/entry.txt"

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space. Refuse to write anything else.
MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    line = ENTRY.strip()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS) or not line.strip():
        raise ValueError(
            "entry must be %d-%d non-blank characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    # Read it back and prove the file holds exactly the line we meant.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("entry.txt does not match the entry line")
    print("wrote %d characters to %s" % (len(written), OUTPUT_PATH))


if __name__ == "__main__":
    main()
