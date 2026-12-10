#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing price
for tomorrow (Friday, Dec 11, 2026) and the single macro catalyst behind it.

Call built 2026-12-10 ~12:05 WIB from a live anchor: BTC $48,778
(CoinGecko, +2.63% 24h; Kraken cross-check $48,802). Context: the Fed
hiked 25 bps to 4.00-4.25% on Dec 9 and projected at least two more hikes
in 2027; BTC reclaimed $50,000 intraday, then slipped back. Thursday's
November CPI print (8:30 a.m. ET, Dec 10) is the scheduled data print
that decides whether the 2027 hike path gets priced out. A soft print
unwinds the hawkish path and carries BTC back through $50,000 into
Friday's close.
"""

import os

ENTRY = (
    "Bitcoin closes Friday at $51,400 after a soft 8:30 a.m. ET November "
    "CPI print forces traders to unwind the Fed's two 2027 hikes."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text == ENTRY, "entry text mismatch"
    out_dir = os.path.dirname(OUTPUT_PATH)
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
