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
import sys

ENTRY = (
    "Bitcoin closes Friday at $51,400 after a soft 8:30 a.m. ET November "
    "CPI print forces traders to unwind the Fed's two 2027 hikes."
)

# Competition gate for the entry text: one line, 1-160 characters.
GATE_MIN = 1
GATE_MAX = 160

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate_entry(text: str) -> str:
    """Return the entry text if it satisfies the gate, else raise."""
    text = text.strip()
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(text)} chars, must be {GATE_MIN}-{GATE_MAX}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != ENTRY:
        raise ValueError("entry text mismatch")
    return text


def write_entry(path: str, text: str) -> str:
    """Write the entry to path and verify the file round-trips exactly."""
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise OSError(f"entry file {path} does not round-trip")
    return path


def main() -> None:
    text = validate_entry(ENTRY)
    try:
        path = write_entry(OUTPUT_PATH, text)
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        path = write_entry(os.path.join("output", "entry.txt"), text)
    print(f"wrote {path} ({len(text.encode('utf-8'))} bytes)", file=sys.stderr)
    print(text)


if __name__ == "__main__":
    main()
