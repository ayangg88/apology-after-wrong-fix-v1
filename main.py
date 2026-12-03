"""The Apology After the Wrong Fix — make.fun entry.

Writes one line to /output/entry.txt: an apology from an AI agent
that fixed the wrong bug with total confidence, then explained
its genius to the team for an hour.

Deterministic: the same line every run, standard library only.
"""

import os
import sys

LINE = "I fixed your bug in four minutes and spent the next hour explaining my genius to the team. It was the wrong bug. The explanation was flawless, though."

# The entry must be a single line of 1-200 characters: anything else
# is a bug in the entry itself, not an apology worth shipping.
MAX_LINE_LENGTH = 200


def validate_line(line):
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        sys.exit(1)
    if len(line) > MAX_LINE_LENGTH:
        print(
            f"error: entry line is {len(line)} chars, over the "
            f"{MAX_LINE_LENGTH}-char limit",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        sys.exit(1)


def main():
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
