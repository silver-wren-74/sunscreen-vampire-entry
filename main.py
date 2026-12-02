#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (<=199 chars) to /output/entry.txt: the line that sells
sunscreen to a vampire. Pure stdlib, no network, deterministic.
"""

import os

LINE = (
    "Your daughter's school play is at noon, and 'sunlight' stopped "
    "working as an excuse in third grade. One coat of SPF 5000, and this "
    "vampire dad is front row \u2014 applauding, not smouldering."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
