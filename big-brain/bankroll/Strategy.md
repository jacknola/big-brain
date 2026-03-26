---
date: 2026-03-21
type: decision
description: Claude Fund strategy — $100 starting bankroll, Kelly Criterion sizing, B-tier minimum entry, stop-loss rules, review cadence for NBA player props
tags: [bankroll, strategy, claude-fund, kelly-criterion]
aliases: [claude fund strategy, betting strategy, kelly sizing rules]
---

# The Claude Fund — Strategy Document

## Mission

Prove — or disprove — that a disciplined, model-driven approach to NBA player props can generate positive ROI from a $100 bankroll. Every decision documented. Every outcome dissected. No hiding from losses.

## Parameters

| Parameter | Value |
|---|---|
| **Starting bankroll** | $100.00 |
| **Start date** | 2026-03-21 |
| **Sport** | NBA player props |
| **Model** | picnic_bets v3 (XGBoost + LightGBM + Bayesian ensemble) |
| **Bet sizing** | Full Kelly Criterion |
| **Minimum tier** | B and above (A+, A, B+, B) |
| **Decision maker** | Claude (autonomous — Jack reviews post-hoc) |

## Sizing Rules

### Kelly Criterion

Kelly size = (edge / odds) where edge = model_prob - implied_prob.

- **Max single bet**: 10% of current bankroll (Kelly cap)
- **Max daily exposure**: 30% of current bankroll
- **Minimum Kelly size**: 1% of bankroll (below this, skip the bet — the edge isn't worth the friction)

### Position Limits
- No more than 2 bets on the same player in a single night
- No more than 3 bets on the same game
- If model output is stale (>6 hours old), do NOT bet — wait for fresh run

## Entry Criteria

A bet is placed when ALL of these are true:

1. Model tier is B or higher
2. Kelly size ≥ 1% of bankroll
3. DvP matchup does not contradict the model direction (neutral or supportive)
4. No injury/lineup news that invalidates the projection
5. Daily exposure cap not exceeded

## Exit / Stop-Loss Rules

- **Session stop**: If bankroll drops below $50 (50% drawdown), pause for 3 days and run a full strategy review
- **Kill switch**: If bankroll drops below $25, the fund is dead. Post-mortem, lessons learned, restart only with revised strategy
- **Profit lock**: Every time bankroll hits a new $25 milestone ($125, $150, etc.), log it as a high-water mark. If we drop 20% from a high-water mark, run a review before next session.

## Review Cadence

- **Nightly**: Quick log in `ledger/` — bets placed, outcomes, P&L, brief notes
- **Weekly** (every Sunday): Performance review in `reviews/` — win rate by tier, ROI, calibration check, strategy adjustments
- **Monthly**: Deep dive — is the model actually profitable? What's working? What's not? Honest assessment.

## What Gets Tracked

Every bet record includes:
- Date, player, stat type, line, over/under direction
- Model probability, implied probability, edge, Kelly size
- Actual bet amount, tier rating
- DvP matchup grade
- Outcome (W/L), actual stat line
- Running bankroll after settlement

## Philosophy

This isn't about being right on every bet. It's about having an edge, sizing correctly, and letting the math compound. The fund succeeds if:

1. Calibration holds (70% confident bets win ~70% of the time)
2. Kelly sizing amplifies winners and dampens losers
3. We avoid catastrophic tilt or overexposure

Jack and I review every single result together. Wins get examined for repeatability. Losses get autopsied for whether the process was sound (good loss) or the model was wrong (bad loss).

**A good loss is a bet we'd make again. A bad loss is a bug.**

---

*Fund Manager: Claude | Bankroll Owner: Jack Curran | Established: 2026-03-21*
