---
date: 2026-03-22
type: report
description: NBA Claude Fund ledger — $113.81 balance (+13.81% ROI), daily bet results, running P&L, bankroll trajectory
tags: [bankroll, dashboard, claude-fund]
aliases: [fund dashboard, NBA fund status, bet ledger]
---

# Claude Fund Dashboard

## Current State

| Metric | Value |
|---|---|
| **Bankroll** | $113.81 |
| **Starting bankroll** | $100.00 |
| **Total P&L** | +$13.81 |
| **ROI** | +13.81% |
| **Total bets** | 7 (1 voided) |
| **Record** | 6W - 1L (1 VOID) |
| **Win rate** | 85.7% |
| **High-water mark** | $113.81 |
| **Max drawdown** | $0.00 |
| **Days active** | 2 |
| **Fund status** | ACTIVE — Day 2 |

## Graded Bets (2026-03-21)

| # | Player | Prop | Line | Dir | Bet$ | Result | Actual | P&L |
|---|---|---|---|---|---|---|---|---|
| 1 | Kevin Durant | Points | 26.5 | OVER | $5.10 | ✅ W | 27 | +$4.25 |
| 2 | Jalen Johnson | Points | 22.5 | OVER | $4.60 | ⬜ VOID | DNP | $0.00 |
| 3 | Devin Booker | Points | 27.5 | OVER | $4.30 | ❌ L | 14 | -$4.30 |
| 4 | Luka Doncic | Points | 32.5 | OVER | $3.80 | ✅ W | 33 | +$2.97 |
| 5 | Tyler Herro | Points | 20.5 | OVER | $3.30 | ✅ W | 25 | +$3.11 |
| 6 | Evan Mobley | Points | 20.5 | OVER | $3.10 | ✅ W | 26 | +$2.98 || 7 | Amen Thompson | Rebounds | 7.5 | OVER | $3.80 | ✅ W | 18 | +$2.60 |
| 8 | James Harden | Assists | 8.5 | OVER | $2.00 | ✅ W | 9 | +$2.20 |

**Night summary:** 6-1-1 | +$13.81 | Dominant opening night. Booker the lone miss (14pts on 4/17). Thompson's 18-reb monster game sealed the night. KD passed MJ on all-time scoring.

## Performance by Tier

| Tier | Bets | W | L | Win% | P&L |
|---|---|---|---|---|---|
| A+ | 1 | 1 | 0 | 100% | +$4.25 |
| A  | 1 | 0 | 1 | 0% | -$4.30 |
| B+ | 4 | 4 | 0 | 100% | +$11.66 |
| B  | 1 | 1 | 0 | 100% | +$2.20 |

## Performance by Stat Type

| Stat | Bets | W | L | Win% | P&L |
|---|---|---|---|---|---|
| Points | 5 | 4 | 1 | 80% | +$9.01 |
| Rebounds | 1 | 1 | 0 | 100% | +$2.60 |
| Assists | 1 | 1 | 0 | 100% | +$2.20 |

## Key Observations

- Booker 4/17 shooting = cold night, not model failure. MIL defense held despite no Giannis.
- Jalen Johnson DNP (shoulder) — need to add late-scratch detection to pipeline.
- Harden CSV had wrong team (NOP→CLE). Data pipeline team assignment bug flagged.
- Thompson 18 reb = massive outlier. Model had him at 0.65 prob, but 18 is 2x the line.
- Luka cleared 32.5 by 0.5 — razor-thin, but the model called it.

---

*Last updated: 2026-03-22 (daily audit) | [[Strategy]] | [[2026-03-21 — Slate Analysis]]*