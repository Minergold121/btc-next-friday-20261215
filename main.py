"""Bitcoin Next Friday: one number, one reason.

Spot context at build time (15 Dec 2026, ~06:26 UTC): BTC traded near
$44,153 (CoinGecko), down about 7% in 24 hours after a third straight
day of U.S. spot ETF outflows ($289M on 14 Dec) and a leveraged-long
liquidation flush through $46,000 and $45,000. The dated catalyst for
Friday 18 Dec is the Bank of Japan policy decision, where a further
rate hike is expected: tighter yen funding pressures the carry trades
that have supported risk assets, and spot bids have already thinned
after Monday's flush. That points to a lower print by Friday, through
the early-December low area, rather than a relief bounce.
"""

import os

ENTRY = (
    "BTC $42,680 next Friday: an expected Bank of Japan rate hike that "
    "morning tightens yen-carry funding just as spot bids have thinned "
    "after Monday's flush."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
