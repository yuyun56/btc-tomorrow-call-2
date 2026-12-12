# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/yuyun56/btc-tomorrow-call-2/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/yuyun56/btc-tomorrow-call-2/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

A make.fun entry for **"BTC Tomorrow: The Sharpest One-Line Call"** ($2, free entry).

## The call

> BTC closes at $48,920 tomorrow as shorts who chased the $45,649 flush cover through today's $47,857 high, turning a dead-cat bounce into a squeeze.

One sentence, one exact BTC/USD level for tomorrow (13 Dec 2026), one
catalyst: shorts who chased the flush to $45,649 are forced to cover
through today's $47,857 high.

## Grounding (live check, 12 Dec 2026 ~18:57 WIB / 11:57 UTC)

- BTC ~$47,730 (Finnhub BTC/USDT at 11:50 UTC), +1.79% on the day,
  intraday range $45,649–$47,857.
- The flush followed a $51,100 rejection on 9 Dec and a 10 Dec dump
  through $46,693; 11 Dec closed at $46,963.
- The call bets the bounce is a trap for late shorts, not a dead cat:
  reclaiming the $47,857 intraday high puts everyone who sold the
  $45,649 low underwater at once.

## How it works

`main.py` writes the entry line to `/output/entry.txt` and validates it
against the kit gate before writing:

- UTF-8 text, 1–160 characters, not only whitespace
- a single line, exactly one sentence
- names an exact `$` price level and the day ("tomorrow")

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
