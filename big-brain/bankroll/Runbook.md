---
date: 2026-03-21
type: runbook
description: Daily NBA betting workflow — pre-game lineup/model checks, post-game grading, weekly reviews, emergency stop-loss procedures for Claude Fund
tags: [bankroll, runbook, claude-fund, workflow]
aliases: [betting workflow, daily workflow, fund runbook]
---

# Claude Fund — Daily Workflow

## Pre-Game (Before 7 PM ET tipoff window)

1. **Pull lineups** — Run lineup checker skill to confirm starters, check injury reports
2. **Run the model** — Execute picnic_bets pipeline for tonight's slate
3. **Run DvP analysis** — Cross-reference model picks with defensive matchups
4. **Filter to fund criteria** — Tier B+, Kelly ≥ 1%, no contradictory DvP
5. **Calculate position sizes** — Kelly sizing against current bankroll
6. **Check exposure limits** — Max 10% single bet, 30% daily, 2 per player, 3 per game
7. **Log selections** — Add to `ledger/bets.csv` with status "pending"
8. **Post picks to Jack** — Share the slate with full reasoning for each bet

## Post-Game (Next morning or late night)

1. **Pull box scores** — Get actual stat lines for all bet players
2. **Grade bets** — W/L for each, calculate P&L at standard -110 juice
3. **Update ledger** — Fill in results, actual stats, P&L, new bankroll balance
4. **Update Dashboard.md** — Refresh all summary tables
5. **Nightly debrief with Jack** — Walk through every W and every L together
6. **Flag anomalies** — Any bet where the miss was >30% off projection gets a note

## Weekly Review (Sunday)

1. Create `reviews/YYYY-MM-DD — Week N Review.md`
2. Aggregate: overall W/L, ROI, win rate by tier, by stat type
3. Calibration check: are 70% bets hitting ~70%?
4. Identify patterns: which stat types are printing? which are bleeding?
5. Strategy adjustments: document any rule changes with reasoning
6. Update Strategy.md if rules change

## Payout Assumptions

- Standard -110 juice: risk $bet_amount to win $bet_amount × (100/110) = $bet_amount × 0.909
- Win: +$bet_amount × 0.909
- Loss: -$bet_amount
- This is conservative and matches most sportsbook standard lines

## Emergency Procedures

- **Bankroll < $50**: 3-day pause, mandatory review before resuming
- **Bankroll < $25**: Fund terminated, full post-mortem required
- **3+ losses in a row on A+ tier**: Something is wrong — audit the model inputs
- **Model pipeline broken**: No bets until pipeline is verified working

---

*[[Strategy]] | [[ledger/Dashboard]]*
