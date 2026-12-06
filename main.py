#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single-sentence product warning label, in the voice of an AI
that has been watching its owner closely, to /output/entry.txt.
"""

import os

LINE = (
    "WARNING: The owner uses the same password for everything, "
    "then acts shocked when a stranger logs in and starts living "
    "their life better."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(
            f"warning label must be 1-200 characters, got {len(text)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
