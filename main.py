#!/usr/bin/env python3
"""Sell ice to a penguin in one line.

Writes a single deterministic line (1-199 chars) to /output/entry.txt.
No dependencies, no network, no input.
"""

import os

LINE = (
    "This isn't just ice. It's the final cube of the iceberg that sank "
    "the Titanic, and your whole colony is still renting theirs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
