"""Writes the one-line entry for the Bathroom Mirror Note contest.

The note (119 of 140 characters) is anchored in a real bathroom object —
the toothbrush in the blue cup — and turns a household mix-up into a
small declaration: some things are only shared on purpose.
"""

import os

LINE = (
    "I moved your toothbrush to the blue cup so we'd stop sharing by "
    "accident — some things I only want to share on purpose."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
