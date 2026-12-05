#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes a single original newspaper headline to /output/entry.txt.
Standard library only, fully deterministic.
"""

import os

HEADLINE = "CRYPTO DEAD AT 17: FAMILY ASKS THAT IN LIEU OF FLOWERS, PLEASE BUY THE DIP"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
