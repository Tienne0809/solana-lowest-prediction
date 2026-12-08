#!/usr/bin/env python3
"""Solana lowest-price prediction entry for make.fun.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a short reason.

Call (locked 2026-12-08 ~14:30Z, from live market data that morning):
  $54.71 - SOL cracks below its $58.68 24-hour low, selloff driving at
  the $53.95 seven-day low.

Basis (see NOTES.md in the workdir for sources):
  - SOL ~$59.7-60.1 at 14:23Z, 24h range $58.68-$62.23, down ~-2% on the day.
  - Down ~-17% on the week and ~-30% on the month; technicals Strong Sell.
  - Dec 5 printed $53.02, Dec 6 printed $55.91 (CoinGecko feed) to $56.49
    (Binance feed): the Dec 5-6 demand zone is $53-$56. $54.71 sits inside
    it, below the Dec 6 low and above the Dec 5 low: a bold sweep of the
    recent lows, not a guess at the floor. It is also clear of every rival
    call seen at scan time ($57.40 / $57.35 / $55.84 / $53.02).
  - No network access in the grading sandbox, so the call is a constant:
    the program is fully deterministic.
"""

import os

ENTRY = "$54.71 - SOL cracks below its $58.68 24-hour low, selloff driving at the $53.95 seven-day low."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
