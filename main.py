#!/usr/bin/env python3
"""One Emoji for the Market Today.

Market check, 6 Dec 2026 ~00:05 WIB (CoinGecko, 24h change):
  BTC  $43,310  -14.3%
  ETH  $1,313.7 -15.4%
  SOL  $55.62   -13.5%

A broad, double-digit crash across every major coin: a bloodbath,
not a dip. The sharpest single glyph for a bloodbath day is the
drop of blood: it says "the market is bleeding" at a glance, with
no words needed, and it could only be today's pick on a day like this.

Writes exactly one emoji to /output/entry.txt (pure stdlib).
"""

import os

EMOJI = "\U0001fa78"  # 🩸 drop of blood


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    # Read back and verify: exactly one emoji, nothing else.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == EMOJI, f"entry.txt mismatch: {written!r}"
    print(f"Wrote entry: {written!r} ({len(written.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
