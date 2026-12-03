#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single funny doomsday prediction line to /output/entry.txt.
Pure Python standard library only; deterministic, no network, no clock.
"""

import os

LINE = (
    "September 31, 2031 \u2014 the missing day finally arrives, and the "
    "universe, with nowhere to put it, deletes the world to make room."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
