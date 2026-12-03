#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the entry -- a single line, the honest review a cat would give
its human -- to /output/entry.txt.
"""

import os

ENTRY = "He wrote me up for 3am zoomies, so I filed back with HR: his warm laptop is mine now. Case closed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
