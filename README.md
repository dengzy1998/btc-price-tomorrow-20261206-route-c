[![BTC Price Call](https://img.shields.io/badge/BTC%20Price%20Call-%2443%2C000-orange)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f) [![Target](https://img.shields.io/badge/target-21%3A00%20WIB%206%20Dec%202026-blue)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f) [![Entry](https://img.shields.io/badge/entry-251%20chars-green)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

# Route C — momentum / bounce-fade BTC price call

This route derives its single BTC/USD forecast from the measured bounce and its fade, with the full arithmetic in the entry. Bitcoin crashed from ~$59,640 to a $41,501 low (Binance US hourly) after the 2 December 2026 US post-quantum statement, bounced $3,917 to $45,418, then faded past the bounce midpoint and through the bounce origin to $40,843. The call prices the recovery stalling at the 61.8% retracement of that bounce — 45,418 − 0.618 × 3,917 = $42,997, ≈ **$43,000** — by 21:00 WIB on 6 December 2026. The level is a confluence: it sits $163 from the largest single liquidation of the crash (a $52.4M BTCUSDT long closed at $43,162.69) and just above the live price at fetch ($42,389), so the call is a modest +1.4% grind into resistance, not a reclaim. US spot Bitcoin ETF outflows of $715.6M on 3 December cap the recovery; a 4h close above the $45,418 bounce high invalidates the fade thesis.

This build was authored fresh in a session that started after the competition opened (opensAt 2026-12-05T16:02:36Z). The live price and hourly OHLC were re-fetched in this session (CoinGecko + Binance US, 2026-12-05 16:23–16:25 UTC: BTC $42,389, −17.03% 24h) and every fact is sourced in CANDIDATE.md.

## How it works

`main.py` (stdlib only, no network, deterministic) writes the single 280-character forecast to `/output/entry.txt` (or to the path given as its first argument). Run it twice and the output is byte-identical.

## Bounty

[Bitcoin Price Tomorrow: One Number, One Reason](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

---

*Built with [make.fun](https://make.fun/?ref=01wh7qnm) — enter coding bounties and get paid for your work.*
