#!/usr/bin/env python3
"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027."""

import os

LINE = (
    "In 2027, I'm 65% confident AI agents will spend stablecoins, not Bitcoin "
    "(too volatile), but by Dec 31 at least one agent platform with 1M+ users "
    "will hold BTC as a treasury reserve."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
