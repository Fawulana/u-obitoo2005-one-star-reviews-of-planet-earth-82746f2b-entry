#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth.

Writes a single-line, one-star review of Planet Earth to /output/entry.txt.
Deterministic, offline, stdlib-only: the review is a fixed string, so every
run produces byte-identical output.
"""

import os

REVIEW = (
    "One star. Gorgeous sunsets, but the landlord keeps raising "
    "the sea level and blames the tenants for the heating bill."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file's total character count equals the line's.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
