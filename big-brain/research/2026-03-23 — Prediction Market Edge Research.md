---
date: 2026-03-23
type: research
description: Kalshi prediction market strategies — forex-style S&P trading, alt-line parlays, NBA-to-Kalshi integration, backtested 121-5 (96%) soft parlay win rate
tags:
  - kalshi
  - prediction-markets
  - trading-strategy
  - edge
aliases: [kalshi research, prediction markets, kalshi trading]
---

# Prediction Market Edge Research

> [!abstract] Summary
> Deep research on how to become profitable on Kalshi prediction markets. Covers market structure, edge sources, forex-style techniques, alternate line stacking, and bankroll management.

## Live Market Inventory (from Kalshi API)

### Highest Volume Markets

| Series | Market | Total Vol | 24h Vol | Last Price | Spread |
|--------|--------|-----------|---------|------------|--------|
| KXNBA | San Antonio NBA Finals | 6.5M | 42.8K | $0.17 | $0.02 |
| KXNBA | OKC NBA Finals | 3.0M | 12.5K | $0.38 | $0.01 |
| KXGDP | Q4 GDP >4% | 210K | 0 | $0.07 | $1.00 |
| KXFED | Fed Rate >3.25% Apr '27 | 5.1K | 45 | $0.52 | $0.58 |
| KXCPI | CPI >1.0% May '26 | 293 | 293 | $0.16 | — |
| KXINX | S&P <6250 Mar 27 | 2.3K | 1.5K | $0.23 | $0.17 |
| KXBTC | BTC price Mar 24 | — | 0 | — | — |

### Market Categories Available

1. **NBA Futures** — Championship winner. High volume on SAS, OKC. Season-long hold.
2. **S&P 500 / NASDAQ** — Short-term price range predictions. DAILY expiry. This is where forex techniques apply.
3. **Fed Rates** — Will FFR be above X by date. Monthly resolution. Cross-ref with CME FedWatch.
4. **CPI / GDP / Jobs** — Economic data predictions. Monthly.
5. **BTC Price** — Daily price range predictions. Cross-ref with exchange data.
6. **Weather** — Temperature records. Low volume currently.
7. **Multi-game sports parlays** — KXMVE series. Combo bets on multiple game outcomes.

## Strategy 1: Forex-Style Trading on S&P 500 / NASDAQ Markets

> [!important] This is the highest-frequency, most actionable strategy

Kalshi has **daily S&P 500 contracts** (KXINX series) that resolve at 4 PM EDT. These are binary options on price ranges — essentially forex binary options with CFTC regulation.

### How to apply forex techniques:

**Technical Analysis:**
- RSI (14) + MACD (12,26,9) on SPY 15-min chart → predict daily range
- Support/resistance levels from daily chart → map to Kalshi strike prices
- VWAP + volume profile → identify where price is likely to settle by 4 PM
- Pre-market futures (ES) → early directional signal before Kalshi prices adjust

**Entry Rules (same as your crypto scanner):**
- All three indicators must align (RSI + MACD + S/R)
- Buy YES on "S&P below X" if bearish setup, NO if bullish
- Size: 5-10% of bankroll per trade
- Take profit at 2:1 reward/risk or let expire

**Data Sources:**
- `yfinance` for real-time SPY data
- CME ES futures for pre-market
- VIX for volatility regime (high VIX = wider ranges = more edge on extremes)
- Economic calendar (FOMC, CPI, jobs = high-vol days with bigger moves)

### Example Trade:
- 9:30 AM: SPY opens at 5,580. RSI oversold. MACD crossing up. Support at 5,550.
- Kalshi: "S&P below 5,500 at 4 PM" trading at $0.15 (YES)
- Your analysis: almost zero chance of -1.4% drop with RSI oversold → buy NO at $0.85
- If S&P stays above 5,500 (very likely): collect $1.00, profit $0.15 per contract
- 100 contracts = $15 profit, $85 risked. 17.6% return on the day.

## Strategy 2: Alternate Line Stacking (Parlay Approach)

> [!tip] Stack favorable alternate lines into structured parlays for positive expected value

The user's insight: you don't always need to find mispriced odds. You can **stack alternate lines that are each individually high-probability** into parlays that compound into positive money.

### How it works on Kalshi:

1. Find 3-4 contracts each priced at $0.80-0.90 (80-90% implied probability)
2. These are "easy" predictions — things very likely to happen
3. Stack them: 0.85 × 0.85 × 0.85 = 61.4% joint probability
4. Cost: $0.85 × 3 legs if separate. But if each wins, collect $3.00 from $2.55 risked.
5. **Key:** The lines must be UNCORRELATED. Same-direction bets on correlated events kill you.

### Example Kalshi Parlay Stack:
- Leg 1: S&P 500 above 5,200 tomorrow (currently at 5,580) → $0.92 YES
- Leg 2: BTC above $70,000 tomorrow (currently at $87K) → $0.88 YES
- Leg 3: Fed rate stays above 3.50% next meeting → $0.81 YES
- Combined cost: $2.61. Payout if all hit: $3.00. Profit: $0.39 (14.9%)
- True probability: ~65.5% (uncorrelated events)
- **Edge: 14.9% return on a 65% probability event**

### Bankroll Management for Parlays:
- **Kelly criterion:** f* = (bp - q) / b where b = (payout/cost - 1)
- **Quarter-Kelly:** Divide optimal by 4 for safety (same as our prop model)
- **Max exposure:** Never more than 20% of bankroll on correlated legs
- **Daily cap:** Max 3-4 parlay stacks per day

## Strategy 3: NBA Model → Kalshi Game Outcomes

Our XGBoost/LightGBM ensemble predicts player props. But the same features (DvP, minutes, pace, usage) can predict **game-level outcomes**:

- **Game total** → Kalshi doesn't have these directly, but multi-game parlays (KXMVE) let you bet on outcomes
- **Championship futures** → Long-term holds based on power rankings
- **Same data, different angle:** If our model says Player A UNDER points + Player B UNDER points for Team X → the game total is likely under → bet the under on Kalshi if available

### Integration Plan:
1. Pull game odds from Odds API (spreads, totals, moneylines) — already in `data/odds.py`
2. Use implied team totals (already computed: `compute_implied_team_totals()`)
3. Compare our implied probabilities to Kalshi KXMVE multi-game prices
4. Flag mismatches >5% as trade signals

## Strategy 4: Economic Calendar Trading

> [!note] This is the "set it and forget it" strategy

**Before CPI/Jobs/GDP releases:**
1. Check Bloomberg consensus, Cleveland Fed Nowcast, Atlanta Fed GDPNow
2. Compare to Kalshi prices
3. If market is pricing a number significantly different from Nowcast → trade

**Data Sources:**
- Cleveland Fed Inflation Nowcast: `https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting`
- Atlanta Fed GDPNow: `https://www.atlantafed.org/cqer/research/gdpnow`
- CME FedWatch: `https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html`
- BLS releases calendar: `https://www.bls.gov/schedule/news_release/`

**Example:**
- Cleveland Fed Nowcast says March CPI = 0.28% MoM
- Kalshi "CPI >0.3%" trading at $0.45
- Nowcast implies <50% chance → sell YES at $0.45 or buy NO at $0.55
- If CPI comes in at 0.28%: collect $1.00 from $0.55 investment → 81.8% return

## Strategy 5: Market Making (Longer Term)

When you have >$1K bankroll:
- Quote both sides on low-liquidity markets
- Bid $0.48, ask $0.52 on a fair-value $0.50 contract
- Earn the spread on every fill
- Risk: inventory risk if market moves against you
- Requires WebSocket feed for real-time price updates

## Bankroll Management Framework

> [!warning] This is where most prediction market traders fail

| Bankroll | Strategy | Max Per Trade | Daily Max | Target Monthly |
|----------|----------|---------------|-----------|----------------|
| $10-50 | Single high-prob picks only | $5 (10%) | $10 (20%) | 20-30% |
| $50-200 | Alt line stacking + singles | $10-20 (10%) | $40 (20%) | 15-25% |
| $200-1K | Diversified: S&P + econ + parlays | $20-50 (5-10%) | $100 (10%) | 10-20% |
| $1K+ | Market making + all strategies | $50-100 (5%) | $200 (10%) | 8-15% |

**Key rules:**
1. **Never risk >10% on a single trade** (even if "sure thing")
2. **Separate bankroll from betting bankroll** — Kalshi money is trading capital
3. **Track every trade** — our tracker CSV pattern applies here too
4. **Drawdown circuit breaker** — if down 25% from peak, stop and reassess
5. **Compound wins** — reinvest profits, don't withdraw until bankroll doubles

## Implementation Priority

### Today (with $10 deposit):
1. **Deposit $10 to Kalshi**
2. **Buy 1-2 high-probability NO contracts** on extreme outcomes (e.g., "S&P below 4,000" at $0.02 → almost free money, $0.98 profit per contract if it stays above)
3. **Paper trade** the S&P forex strategy for 3 days to validate

### This Week:
4. Build S&P 500 scanner — pulls SPY data + Kalshi KXINX prices, flags mismatches
5. Build economic calendar alerts — track CPI/jobs/Fed, compare to Kalshi
6. Run 5-10 real trades with $1-2 each

### Next Week:
7. Scale to $50-100 if profitable
8. Add alternate line parlay stacking
9. Integrate NBA model signals for KXMVE multi-game markets

## Backtested Results: Soft Parlay Strategy

Full season simulation (Oct 2025 — Mar 2026) using `leaguegamelog` bulk data:

| Config | Record | Win% | ROI | $10/day | $100/day |
|--------|--------|------|-----|---------|----------|
| 12-leg 1O/11U (SAFE) | 121-5 | 96.0% | +106.5% | $319/mo | $3,190/mo |
| 10-leg 1O/9U | 123-3 | 97.6% | +109.9% | $330/mo | $3,300/mo |
| 8-leg 1O/7U | 129-3 | 97.7% | +85.7% | $257/mo | $2,570/mo |
| 6-leg 1O/5U | 134-3 | 97.8% | +61.4% | $184/mo | $1,840/mo |

**Key finding:** UNDER legs are king. 1 OVER + rest UNDER is optimal across all leg counts. More legs = higher ROI because payout scales faster than probability drops.

**Longest win streak:** 56 days. **Longest loss streak:** 2 days.

**Loss causes:** Freak events only — injury early exits (Giannis 2 PTS), random role player explosions (Brook Lopez 31 PTS, Harrison Barnes 31 PTS).

## Related Notes

- [[picnic-bets-final/picnic_bets/data/odds.py]] — already pulls spreads/totals/moneylines
- [[kalshi-agents/kalshi_agents/kalshi/client.py]] — REST client with order placement
- [[infrastructure/2026-03-23 — Proxmox Supercharger Plan]] — Kalshi bot runs on PVE
- [[research/2026-03-21 — Parlay Edge Cases]] — correlation checks for parlay stacking
