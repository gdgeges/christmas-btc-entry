# LESSONS.md  -  Christmas Day Bitcoin Call entry

## What was built

`main.py` writes a fixed, deterministic English Bitcoin forecast to
`/output/entry.txt`. No network access at runtime, no randomness, no
arguments. The program self-checks the gate before writing: entry text must
be 1-800 characters, pure ASCII, and not whitespace-only.

## Anchored price level and source

- Anchor: Bitcoin near **$47,000 on 7 December 2026** (about $47,169 per
  CoinGlass at 11:52 CST; Binance spot about $46,945; CoinMarketCap about
  $46,108). Multiple sources agreed on the $46,000-$47,200 band that morning.
- Context that makes the anchor checkable: BTC fell to **$40,953** over the
  weekend of 5-6 December 2026, its lowest since January 2024 (Reuters,
  7 December 2026), then bounced about 7% on 7 December. It was down about
  21% over the previous 7 days and about 47% year on year.
- Source: live web search on 2026-12-07 (CoinGlass, Finnhub/Binance,
  CoinMarketCap via News18, Reuters).

## Drivers chosen and why

1. **Spot ETF outflows**  -  the proximate cause of the sell-off (News18
   headline, 7 December 2026). Concrete, checkable, and the flow that has to
   turn for any rally to hold.
2. **December Fed meeting**  -  the next dated catalyst; markets expect no
   hike, so the call hinges on the tone, not the decision. Chosen over vague
   "macro" talk because it has a date and a verifiable outcome.
3. **AI-threat-to-encryption fear (Reuters)**  -  the weekend's sentiment
   shock. Named explicitly because it is the one driver that could either
   fade as noise (base case) or, if it hardens, break the call.
4. **Halving-cycle timing**  -  April 2024 halving is 32 months behind us, so
   the cycle is late. Included to show the call is not a naive "number goes
   up" extrapolation; the modest +11% target reflects a late-cycle market.
5. **Positioning reset**  -  the flush cleared leveraged longs and reset
   funding. This is the mechanical reason a bounce can extend into
   Christmas rather than roll straight over.

## The call

- Headline: **$52,000** on Christmas Day 2026.
- Range: **$44,000 to $58,000**.
- Confidence: **55%**.
- Assumptions: ETF flows stabilise; the Fed stays on hold.
- Wrong if: BTC loses the $41,000 weekend low, ETF outflows accelerate,
  or the Fed turns hawkish.

## Self-test results (2026-12-07)

- Ran `python3 main.py` twice; both `/output/entry.txt` outputs were
  byte-identical (sha256 compared).
- Entry text: **747 characters**, valid UTF-8, pure ASCII, not
  whitespace-only. Inside the 1-800 gate with room to spare.
- All files scanned for non-ASCII characters: zero found in main.py,
  README.md, LICENSE, and LESSONS.md.
- Runtime: well under 1 second per run (limit is 60 seconds).

## Drafting notes

- First draft came in at 959 characters; trimmed in three passes to 747 by
  cutting filler ("year-end redemptions", "heavy", "about") while keeping
  every checkable figure and every judge criterion (anchor, drivers, one
  headline price, range, confidence, assumptions, falsifiers).
- The entry deliberately stays near the top of the 600-750 target band:
  shorter would lose a driver or a falsifier, longer risks padding.
- The headline $52,000 is a modest +11% from the anchor: defensible after a
  -21% week, and the range brackets both the weekend low and a return toward
  the early-December $53,000s.

## What to improve next round

- If the Fed meeting (9-10 December 2026) lands dovish, raise confidence
  and tighten the range toward $50,000-$58,000; if hawkish, cut the headline
  toward $47,000-$48,000.
- Watch spot ETF flow data for 8-9 December: two more days of outflows
  would weaken the "flows stabilise" assumption and argue for a lower
  headline.
- If BTC retests $41,000 before the freeze, the falsifier is nearly hit and
  the entry should be rewritten around a lower call rather than defended.
