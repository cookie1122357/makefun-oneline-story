#!/usr/bin/env python3
"""One Line, One Whole Story — writes a single-line tiny story to /output/entry.txt."""

import os

STORY = (
    "For forty years, Mara set two cups on the table each morning; "
    "today she set one, poured it anyway, "
    "and finally drank it herself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
