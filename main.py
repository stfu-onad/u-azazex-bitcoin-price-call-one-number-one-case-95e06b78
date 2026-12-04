#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes one 280-character forecast to /output/entry.txt: a specific
BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the
reasoning behind that number.
"""

import os

FORECAST = (
    "$54,300 at 21:00 WIB, 5 Dec 2026. BTC crashed 12% from $59,500 to "
    "$50,730 on quantum fears, RSI 19, deeply oversold, so a bounce from "
    "$52,700 to the $54,759 resistance is likely, but fear caps it below. "
    "Wrong if $50,700 breaks and panic selling resumes."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # The file is the forecast and nothing else: no trailing newline.
        f.write(FORECAST)


if __name__ == "__main__":
    main()
