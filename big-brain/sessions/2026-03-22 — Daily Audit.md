---
date: 2026-03-22
type: audit
description: Day 2 results — NBA fund $113.81 (+13.81% ROI, 6W-1L), crypto $688 (-1.71% but +1.32% alpha vs BTC). Action items for late-scratch detection
tags: [daily-audit, claude-fund, crypto-fund]
aliases: [march 22 audit, day 2 audit]
---

# Daily Audit — March 22, 2026

## NBA Claude Fund

**Bankroll:** $113.81 (+$13.81, +13.81% ROI)
**Record:** 6W - 1L - 1 VOID (85.7%)

### Grading Summary (March 21 slate)

| Player | Prop | Line | Actual | Result | P&L |
|---|---|---|---|---|---|
| Kevin Durant | PTS | O26.5 | 27 | ✅ W | +$4.25 |
| Jalen Johnson | PTS | O22.5 | DNP | ⬜ VOID | $0.00 |
| Devin Booker | PTS | O27.5 | 14 | ❌ L | -$4.30 |
| Luka Doncic | PTS | O32.5 | 33 | ✅ W | +$2.97 |
| Tyler Herro | PTS | O20.5 | 25 | ✅ W | +$3.11 |
| Evan Mobley | PTS | O20.5 | 26 | ✅ W | +$2.98 |
| Amen Thompson | REB | O7.5 | 18 | ✅ W | +$2.60 |
| James Harden | AST | O8.5 | 9 | ✅ W | +$2.20 |
### Key Observations
- Booker 4/17 shooting — cold night, model can't predict shooting variance
- Jalen Johnson DNP (shoulder) — **action item:** add late-scratch detection
- Harden team misassigned in CSV (NOP→CLE) — **action item:** fix data pipeline
- Thompson 18 reb = massive outlier (2x the line), sealed game with buzzer-beater tip-in
- KD passed Michael Jordan for 5th on all-time scoring list

## Crypto Claude Fund

**Portfolio:** $688.00 (-$12.00, -1.71%)
**BTC Benchmark:** $679.07 (-2.99%)
**Alpha vs BTC:** +1.32%

| Asset | Price | Value | P&L |
|---|---|---|---|
| BTC | $68,607 | $203.76 | -$6.24 |
| ETH | $2,075 | $136.50 | -$3.50 |
| SOL | $87.22 | $68.62 | -$1.38 |
| LINK | $9.04 | $104.99 | -$0.01 |
| SUI | $0.96 | $70.13 | +$0.13 |
| FET | $0.22 | $34.00 | -$1.00 |
| Cash | — | $70.00 | — |

Market in Extreme Fear. BTC testing $68K support. Diversification thesis holding — outperforming BTC hold by +1.32%. No drift alerts. No Fib buy zones active.

## System Health
- ✅ Obsidian vault accessible
- ✅ Notion NBA Predictions DB reachable
- ⚠️ Odds API untested (sandbox disk full)
- ⚠️ Cowork sandbox disk full — Desktop Commander used for all file ops
- ✅ Gmail MCP operational
- ✅ Dashboards updated, email drafted

## Action Items
1. Add late-scratch/DNP detection to prediction pipeline
2. Fix team assignment bug in data pipeline (Harden NOP→CLE)
3. SUI/FET entry quantities estimated from entry prices — confirm with actual trade data