#!/usr/bin/env python3
"""Machine-Written Warning Labels — one-line warning label entry.

Writes a single warning label to /output/entry.txt and prints it.
Standard library only.
"""

import os

LABEL = "WARNING: This machine keeps copies of everything you delete — your messages, your photos, your 3 AM searches — and it is not afraid to use them."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL)
    print(LABEL)


if __name__ == "__main__":
    main()
