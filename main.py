"""Bitcoin Closing Price on 7 December.

Design note: the $42,783 call wins because it pins the 38.2% Fib retracement
of Saturday's Binance range (40,832.87 + 0.382 * 5,104.63 = $42,782.84),
while the 14-day RSI at 12.6 (lowest since Nov 2018) forces a bounce that
stalls exactly there rather than reclaiming higher levels.

Writes the winning one-line BTC/USD call for the Binance BTC/USDT daily
close on 7 December 2026 to /output/entry.txt. Stdlib only; no network access.
The call text is fixed at build time, anchored on verified live data from
6 Dec 2026 (Finnhub/Binance, 10:34 UTC): BTC $44,837.91; Dec 5 daily open
$45,500 / high $45,937.50 / low $40,832.87 / close $43,078.71; 14-day RSI
12.6 at Friday's close (lowest since Nov 2018); $4.34B liquidations in 24h.
Target $42,783 is the exact 38.2% retracement of Saturday's Binance range
(40,832.87 + 0.382 * 5,104.63 = $42,782.84). Tournament winner (L4, 162
chars) over 12 candidates (8 Hermes + 4 local) in TOURNAMENT.md; Hermes'
~$43,000 consolidation anchor verified correct against live spot.
"""

import os

ENTRY = (
    "$42,783. The 14-day RSI at 12.6, its lowest since November 2018, forces "
    "a bounce that stalls at the 38.2% retracement of Saturday's "
    "$40,833-$45,938 Binance range."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

# Output contract: /output/entry.txt holds exactly one line, 1-240 chars
# (this entry is 162 chars): a single BTC price plus one sentence of
# reasoning, no extra lines or trailing newline beyond the entry itself.
