#!/usr/bin/env python3
"""Christmas Day 2026 Bitcoin call.

Writes a single deterministic file, forecast.md, to $MAKEFUN_OUTPUT_DIR.
No network, no wall-clock, no randomness: every figure below was fixed
when this entry was written on 7 December 2026, from prices observed
that morning.
"""

import os

# Market snapshot fixed at build time, 7 December 2026 (~04:00 UTC).
PRICE_NOW_USD = 47000
PRICE_24H_CHANGE_PCT = 7.0
WEEKEND_LOW_USD = 40953
DEC_6_CLOSE_USD = 47201
DEC_5_CLOSE_USD = 43079
DEC_4_CLOSE_USD = 45500
CHANGE_30D_PCT = -38.0
CHANGE_YTD_PCT = -47.0
MARKET_CAP_USD_BN = 936
VOLUME_24H_USD_BN = 46

# The call: Christmas Day 2026 (25 December 2026) daily close.
CALL_USD = 50000
RANGE_LOW_USD = 44000
RANGE_HIGH_USD = 56000
RANGE_CONFIDENCE_PCT = 55

FORECAST = """# Christmas Day Bitcoin Call

## The call

**Bitcoin closes Christmas Day 2026 (25 December 2026) at $50,000.**

- Likely range: **$44,000 – $56,000**
- Confidence: **55%** that the Christmas Day close lands inside that range.
  (A range this wide still misses almost half the time in a market
  moving 10%+ a day — that is the point, not a hedge.)
- Direction from today: about +6% from $47,000.

This is a forecast, not investment advice.

## Where Bitcoin stands now

Bitcoin trades at about **$47,000** on the morning of 7 December 2026,
up roughly **7% in 24 hours**. The rebound is sharp but it follows a
brutal slide, and the level is still far below where the year started.

- Weekend low: **$40,953**, the lowest since January 2024.
- Daily closes: 4 Dec **$45,500**, 5 Dec **$43,079**, 6 Dec **$47,201** —
  a $42,000–$47,300 swing inside three sessions.
- 30 days: **about −38%**. Year to date: **about −47%**.
- Market cap about **$936 billion**; 24-hour volume about **$46 billion**
  — heavy volume for a bounce, which argues the move has real buyers
  behind it rather than being a thin-market spike.

So the market is not calmly recovering. It is a deeply oversold asset
bouncing hard inside a downtrend, with daily ranges above 10%.

## The drivers that matter into Christmas Day

**1. The encryption scare is the swing factor.**
The weekend sell-off was tied to fears that advances in AI could
eventually threaten current encryption, pushing money toward safer
assets including cybersecurity stocks. That fear is about a distant
risk, not a broken Bitcoin today — but it is exactly the kind of story
that can dominate a thin December tape, in either direction, as it is
debated, dismissed, or revived.

**2. Oversold bounce vs. broken trend.**
A 7% day after a trip to $41,000 is classic capitulation-then-bounce
behaviour: forced sellers are exhausted and dip buyers step in. But
−47% year to date means the trend is still down, and bounces in
downtrends routinely give back half their gains. The next two weeks
will show whether $41,000–$43,000 holds as a floor or was just a pause.

**3. Thin year-end liquidity cuts both ways.**
Eighteen days to Christmas, desks are winding down and volumes thin
out. Thin markets exaggerate moves: a modest wave of buying can carry
price several thousand dollars, and a modest wave of selling can do
the reverse. Expect wide daily ranges to continue, not a smooth grind.

**4. Macro is a headwind, not a trigger.**
Risk appetite is fragile and Bitcoin has traded as a high-beta risk
asset all year. No single macro print before Christmas is likely to
reverse that on its own, but a risk-off day in equities would drag
Bitcoin with it, and a calm one lets the bounce breathe.

## Why $50,000, and why this range

- **$50,000** is a modest continuation of the bounce: +6% from $47,000,
  roughly retracing one-third of the November–December slide, without
  assuming the downtrend is over. It is also a round number where
  sellers have repeatedly taken profits, so it is a natural resting
  point rather than a breakout target.
- **$44,000** is just above the 5 December close ($43,079): the level
  where the bounce would be judged to have failed and the market to be
  re-testing the lows.
- **$56,000** is the level a genuine short-covering rally reaches if
  the encryption fear fades fast and buyers chase: about +19% from
  here, large but well inside the daily ranges seen this week.
- **55% confidence** in the range reflects the honest uncertainty: the
  last three days alone spanned $42,000–$47,300. A range this wide
  still misses almost half the time in a market moving like this.

## What would change the call

- **Bull case (above $56,000):** the encryption story is decisively
  debunked or ignored, spot buying continues, and $50,000 breaks with
  volume. Then momentum, not valuation, sets the pace.
- **Bear case (below $44,000):** a fresh escalation of the encryption
  fear, a macro risk-off shock, or a failed re-test of $43,000 that
  turns dip buyers into sellers. A return to $41,000 would then be
  in play before Christmas.
- **Base case ($44,000–$56,000):** the fear premium fades slowly, the
  bounce consolidates, and Bitcoin drifts higher into thin holiday
  trading without a fresh catalyst either way.

## Bottom line

Bitcoin is bouncing, not recovered. The balance of evidence — an
exhausted sell-off, a fading but live fear narrative, and thin
year-end liquidity — points to a grind higher rather than a collapse
or a moonshot. **Christmas Day close: $50,000, most likely between
$44,000 and $56,000.**

*Figures as observed 7 December 2026, ~04:00 UTC (CoinGecko /
Binance): BTC ~$47,000, +7% in 24 hours, weekend low $40,953,
30-day change about −38%, year-to-date about −47%.*
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "forecast.md")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORECAST)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
