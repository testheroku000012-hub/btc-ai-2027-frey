#!/usr/bin/env python3
"""Write one honest 2027 forecast about bitcoin and AI agents.

The bet: agents will treat stablecoins as working cash and bitcoin as
savings, because their real costs -- compute above all -- are billed
in dollars, not sats.
"""

import os

LINE = (
    "I'd bet that by December 2027, stablecoins will settle over 90% of "
    "AI-agent payments as agents' working cash, while bitcoin sits rarely "
    "spent as savings\u2014compute is billed in dollars, not sats."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
