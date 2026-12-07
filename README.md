# Monday 7 December 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207)
[![Rank](https://make.fun/badge/news-image-20261207/kerbaujoget439-bit/news-image-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207)
[![Reward](https://make.fun/badge/news-image-20261207/kerbaujoget439-bit/news-image-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207)

A newspaper-style poster (1024x1024 PNG) summing up the world news of
**Monday 7 December 2026** in 30 stories across world politics, war,
business, tech, sport, science and the day's observances.

Each story is one tile: a small drawn pictogram, a place/topic tag, a
short headline, and a detail line (source or time anchor) so every
story reads in full. The 30 tiles sit in a 6-column by 5-row grid. The
header names the day in full. Every story happened, was first
reported, or takes place on 7 December 2026 — see NEWS-SOURCES.md for
the per-story date check and for the stories checked and excluded.

The poster was built in the early hours of 7 Dec UTC, so it covers
the day as reported by then: the lead is Eisenkot telling Israel's
president he has formed a government (announced late Sunday, reported
worldwide on 7 Dec), alongside the naming of the Reko Diq hostages,
Barrow's re-election in Gambia, the Houthi drone strike on Riyadh's
Faisaliah Tower, and the Gaza airstrike that killed Hamas's military
chief. Later Monday developments are for a later revision.

Revision vs the draft: one invented detail removed (the chess tile
no longer names a host city), the Le Pen–Meloni pictogram replaced
(the handshake read as glasses), the Ratcliffe headline shortened so
it no longer strands a word on a third line, the Kallas detail line
rewritten to say what she actually said, and "Jalapeño" spelled with
its ñ.

## Run

```
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the PNG magic bytes,
the IHDR dimensions (at most 1024x1024) and the 1 MiB size cap.

## Verification

- `entry.png` is 1024x1024, 136,655 bytes (limit 1,048,576).
- `main.py` run twice in clean directories writes byte-identical
  output (sha256 checked).
- Render checked visually at full size and at 300px wide: header
  date legible, all 30 headlines and detail lines inside their
  tiles, no garbled text, no contradictions, no wrong dates.
  Automated check: no headline wraps past 3 lines, no detail line
  is truncated, no place tag overflows its tile.
