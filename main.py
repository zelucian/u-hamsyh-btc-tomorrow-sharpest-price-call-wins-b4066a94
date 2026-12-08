"""BTC Tomorrow: Sharpest Price Call Wins entry.

Writes a sharp, two-sentence Bitcoin call for tomorrow (9 December 2026)
to entry.txt: direction, the single key catalyst, and one exact
invalidation level.

Standard library only. No network access at runtime: all figures are
researched constants, embedded below with their sources in comments.
"""

import os

# --- Researched figures (8 Dec 2026) --------------------------------------
# BTC ~$47,800 on 8 Dec 2026 (CoinGecko via Bybit, 07:39 UTC); it broke
# above $48,000 intraday (OKX market data via PANews, 8 Dec 2026).
# Saturday low ~$40,875, the lowest since January 2024 (Barron's /
# CoinDesk, 7-8 Dec 2026); the rebound to ~$48,000 is ~17% off that low.
# US spot BTC ETFs: $1.8bn net outflows in the week ended 4 Dec 2026,
# the second-largest weekly outflow since launch; November 2026 set the
# monthly record at $6.2bn (SoSoValue via CoinMarketCap / CoinDesk,
# 7-8 Dec 2026). No fresh spot buying behind the bounce.
# FOMC meets 8-9 Dec 2026; the decision lands 9 Dec at 2:00 p.m. ET and
# markets widely expect a 25bp HIKE to 4.00-4.25% from 3.75-4.00%, with
# Chair Kevin Warsh's press conference at 2:30 p.m. ET (FXStreet,
# Wealthy Pot, J.P. Morgan, 6-8 Dec 2026). A hike is a headwind for BTC.
# The quantum-encryption panic that drove the crash eased after a joint
# OpenAI / Anthropic statement on 5 Dec 2026 (CoinDesk, TradingView).
# $50,000 is the round number BTC lost on Friday 4 Dec and the bullish
# trigger: a close above it would confirm real buyers (CoinEdition,
# 8 Dec 2026). $45,000 is the next support below and the bearish
# trigger for the same session (CoinEdition, 8 Dec 2026) — the call's
# $45,000 target is that level, not a round-number guess.

ENTRY_TEXT = (
    "Bitcoin falls to $45,000 tomorrow as the Fed's widely expected "
    "25-basis-point hike to 4.00-4.25%, announced at 14:00 ET on "
    "9 December, punctures a short-covering rebound from Saturday's "
    "$40,875 low that record ETF outflows never supported. The call is "
    "dead if Bitcoin closes 9 December above $50,000, the round number "
    "it lost on Friday and the level that would prove real spot buyers "
    "have returned."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
