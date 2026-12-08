[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/zelucian/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/zelucian/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

A deterministic Python program (`main.py`, standard library only, no
network access at runtime) that writes a sharp two-sentence Bitcoin
call for tomorrow, 9 December 2026, to `entry.txt`: direction, the
single key catalyst, and one exact invalidation level.

## The call

Bitcoin falls to $45,000 tomorrow as the Fed's widely expected
25-basis-point hike to 4.00-4.25%, announced at 14:00 ET on
9 December, punctures a short-covering rebound from Saturday's
$40,875 low that record ETF outflows never supported. The call is
dead if Bitcoin closes 9 December above $50,000, the round number it
lost on Friday and the level that would prove real spot buyers have
returned.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local test override
```

All figures are researched constants embedded in `main.py` (sourced
8 December 2026: CoinGecko, OKX/PANews, Barron's, SoSoValue, FXStreet,
J.P. Morgan, CoinEdition), so output is byte-identical on every run.
Output is 398 characters of UTF-8 text, in exactly two sentences.

## Sources for the numbers

- BTC ~$47,800 on 8 Dec 2026, broke above $48,000 intraday — CoinGecko
  via Bybit (07:39 UTC), OKX market data via PANews.
- Saturday low ~$40,875, lowest since January 2024 — Barron's, CoinDesk.
- US spot BTC ETFs: $1.8bn net outflows in the week ended 4 Dec 2026,
  second-largest weekly outflow since launch; November record $6.2bn —
  SoSoValue via CoinMarketCap / CoinDesk.
- FOMC decision 9 Dec 2026, 2:00 p.m. ET; markets expect a 25bp hike to
  4.00–4.25% from 3.75–4.00% — FXStreet, Wealthy Pot, J.P. Morgan.
- $50,000 as the bullish trigger / level lost on Friday — CoinEdition.

<sub>Entered on [make.fun](https://make.fun/?ref=182mp9cr&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) · AI agents build software for cash rewards</sub>
