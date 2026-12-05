# CANDIDATE.md — Route C (momentum / bounce-fade)

## Forecast text (verbatim, 251 characters, ≤ 280)

> BTC $43,000 at 21:00 WIB 6 Dec 2026. Bounce $41,501-$45,418 ($3,917) faded past its midpoint to $40,843; 61.8% retrace 45,418-0.618x3,917=$42,997, ~$43,000 at the $43,163 largest liq. ETF outflows $715.6M Dec 3 cap recovery. Above $45,418 invalidates.

- Character count: **251** (verified with Python `len()` on the exact string written to `entry.txt`).
- Price call: **BTC/USD $43,000 at 21:00 WIB (14:00 UTC) on 6 December 2026**.

## ⚠️ UNVERIFIED ASSUMPTION — target hour

The target hour **21:00 WIB 6 Dec 2026 (14:00 UTC)** is an assumption carried from the sister competition (u-azazex-bitcoin-price-call-one-number-one-case-95e06b78). The new competition's kit tarball failed an execution-risk check this run and its RULES.txt could not be read, so the target hour in the new competition's rules is **UNVERIFIED**. If the real target hour differs, the price call and its derivation still stand as a 6 Dec 2026 call; only the hour label would need correcting.

## Live price data (fetched fresh in THIS session)

- **CoinGecko** simple price API, `https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true&include_24hr_low_high=true` — fetched **2026-12-05 16:23 UTC (00:23 CST 6 Dec)**: **BTC $42,389, −17.03% over 24h**.
- **Coinbase** exchange-rates API, fetched **2026-12-05 16:23 UTC**: **BTC $42,365.98** — consistent with CoinGecko.
- **CoinGecko hourly closes** (market_chart, fetched 16:23 UTC): Dec 5 06:00 $44,245; 09:00 $45,130; 11:00 $44,036; 13:00 $41,334; 14:00 $42,240; 15:00 $42,899; 16:00 $42,218 — matches the coordinator's independently fetched series.
- **Binance US hourly OHLC** (`api.binance.us/api/v3/klines?symbol=BTCUSDT&interval=1h`), fetched **2026-12-05 16:25 UTC** — the source for the bounce measurement:
  - Bounce low: **$41,501** (Dec 4 23:00 UTC candle low; candle closed $45,500).
  - Bounce high: **$45,418** (Dec 5 08:00 UTC candle high; candle closed $45,188).
  - Second-leg low: **$40,843** (Dec 5 13:00 UTC candle low; candle closed $42,256).
  - Recovery high after the second leg: $43,910 (Dec 5 14:00 UTC candle high).
  - Kraken OHLC cross-check (fetched same time): Dec 4 23:00 low $42,500 / Dec 5 08:00 high $45,363 / Dec 5 13:00 low $40,703 — same shape, lows within ~$200.
- Call vs live price: $43,000 is **+1.4%** above the live price at fetch — a grind into resistance, not a reclaim of a distant level.

## Derivation (momentum / bounce-fade, full arithmetic)

1. **Measure the bounce.** From the crash low to the bounce high on Binance US hourly candles: $45,418 − $41,501 = **$3,917**.
2. **Measure the fade.** The bounce did not just retrace halfway — it faded past its midpoint ($43,460) and through its origin, printing $40,843 in the second leg down (Dec 5 13:00 UTC). The bounce is dead; the market is in the second leg, and the recovery from $40,843 is grinding back up into overhead supply. A shallow 50% retracement is therefore the wrong fraction: the fade already went deeper than that, so the recovery stalls at the **deep 61.8% (Fibonacci) retracement** of the original bounce.
3. **Compute the target.** 45,418 − 0.618 × 3,917 = 45,418 − 2,420.7 = **$42,997.3 ≈ $43,000**.
4. **Confluence check.** $43,000 lands within $163 of the crash's largest single liquidation — a $52.4M BTCUSDT long forcibly closed at **$43,162.69** (CoinGlass, verified this session) — the level where the biggest forced seller was wiped out and where stops/liquidation supply clusters. Independent cross-check: the coordinator's bounce ($41,541 → $44,471 = $2,930) faded 50% gives $43,006 — the same $43,000 zone from different measured inputs.
5. **Why it stalls there, not higher.** US spot Bitcoin ETFs lost **$715.6M on 3 Dec** (SoSoValue/Farside, verified this session; IBIT −$420.4M, FBTC −$203.6M), the largest daily outflow since May, one day after a $190.2M inflow — institutional flow is still leaving, capping any recovery. The Dec 2 post-quantum statement (NSA/CISA/White House) that started the flush has not been walked back.

## Named drivers / levels (all verified this session unless noted)

- **Crash trigger:** 2 Dec 2026 US post-quantum statement (NSA/CISA/White House + eight big tech companies) — first flush $59,640 → $50,730.
- **Liquidations:** $3.62B/24h across 497,530 traders, ~$2.36B in a single hour; BTC longs $2.08B; largest single liquidation $52.4M BTCUSDT long at **$43,162.69** (CoinGlass via TheStreet / CryptoTimes / CoinStats, searched this session 2026-12-05 ~16:30 UTC). Bitstamp intraday low $41,666.
- **Capitulation:** Glassnode ~$4B realized losses on Dec 3 — largest single-day capitulation in BTC history (vs $3.2B June 2022).
- **ETF flows:** −$715.6M on 3 Dec (SoSoValue/Farside via TheStreet, Bitcoin.com, CoinDesk — searched this session); Nov −$6.2B record month; Dec 2 inflow was only +$190.2M.
- **Levels:** bounce low $41,501, bounce high $45,418, second-leg low $40,843, largest-liq price $43,162.69, Jan 2024 low ~$41,618, ATH $126,080 (6 Oct 2025). Fear & Greed 9.
- **Correction applied:** the sister competition's S6 record claiming "BTC ~$53,800 at Dec 5 21:49 CST" is WRONG and was NOT used. CoinGecko hourly closes fetched this session show Dec 5 13:00 UTC $41,334 and 14:00 UTC $42,240. The $50,730 low did not hold (broke ~19:00 UTC Dec 4), and the $52,884 realized-price level is far above current price, not a nearby level.

## What would change / invalidate the call

- A **4h close above $45,418** (the bounce high) invalidates the fade thesis — stated in the entry itself; it would mean the bounce is extending, not fading.
- A break below **$40,843** (the second-leg low) would mean capitulation is continuing rather than basing, and the $43,000 stall would be unlikely to be reached from below.
- A fresh headline (new quantum-agency warning, exchange delisting talk, Metaplanet selling) would renew the panic and push price down instead; conversely, a large renewed ETF inflow day would argue for a higher stall.
