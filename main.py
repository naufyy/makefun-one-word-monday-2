#!/usr/bin/env python3
"""Entry for make.fun: One Word Monday.

Writes a single word to /output/entry.txt: "snoozed", the Monday the
alarm clock keeps hitting snooze on. One word, no explanation, the
feeling of a Monday that refuses to start.
"""

import os

ENTRY = "snoozed"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
