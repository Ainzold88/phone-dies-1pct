#!/usr/bin/env python3
"""Phone Dies at 1% entry.

Writes one funny line about a phone dying at 1% battery to
/output/entry.txt — exactly the text below, byte for byte.

The joke: even at 1%, the phone dies before the love letter to the
charger finishes — the battery ghosts its owner like a bad date.
"""

import os

ENTRY = (
    "My phone hit 1%, I typed 'I love you' to my charger, and it "
    "still died mid-sentence \u2014 even my battery ghosts me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
