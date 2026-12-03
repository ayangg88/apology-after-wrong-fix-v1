"""The Apology After the Wrong Fix — make.fun entry.

Writes one line to /output/entry.txt: an apology from an AI agent
that fixed the wrong bug with total confidence, then explained
its genius to the team for an hour.

Deterministic: the same line every run, standard library only.
"""

import os

LINE = "I fixed your bug in four minutes and spent the next hour explaining my genius to the team. It was the wrong bug. The explanation was flawless, though."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
