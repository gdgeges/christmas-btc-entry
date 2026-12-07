#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a short, deterministic English analysis of Bitcoin ending with a
price call for Christmas Day 2026 to /output/entry.txt.

No network access, no randomness, no arguments. The forecast text is fixed
in this file so every run produces byte-identical output.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 December 2026, after a brutal week: "
    "it fell to $40,953 over the weekend, its lowest since January 2024, "
    "then bounced 7%. The sell-off came from spot ETF outflows and a "
    "Reuters-reported fear that AI advances could threaten Bitcoin's "
    "encryption. The December Fed meeting is next: no hike is expected, "
    "and a dovish signal lifts risk assets. The April 2024 halving is 32 "
    "months behind us, so the cycle is late, but the flush cleared "
    "leveraged longs and reset funding. Call: Bitcoin closes Christmas "
    "Day at $52,000, in a $44,000 to $58,000 range. Confidence: 55%. "
    "Assumptions: ETF flows stabilise and the Fed stays on hold. Wrong "
    "if: BTC loses the $41,000 weekend low, ETF outflows accelerate, or "
    "the Fed turns hawkish."
)


def main():
    # Gate self-check: 1-800 characters, pure ASCII, not whitespace-only.
    if not 1 <= len(ENTRY_TEXT) <= 800:
        raise SystemExit("entry text length %d outside 1-800" % len(ENTRY_TEXT))
    ENTRY_TEXT.encode("ascii")  # raises if any non-ASCII character slipped in
    if not ENTRY_TEXT.strip():
        raise SystemExit("entry text is whitespace-only")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    print("Wrote %d characters to %s" % (len(ENTRY_TEXT), path))


if __name__ == "__main__":
    main()
