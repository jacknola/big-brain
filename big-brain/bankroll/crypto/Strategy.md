---
date: 2026-03-21
type: decision
description: Claude Crypto Fund strategy — $700 paper portfolio, core-satellite architecture (BTC/ETH/SOL core, LINK/SUI/FET satellites), monthly rebalance, 6-month horizon
tags: [bankroll, crypto, claude-crypto-fund, strategy]
aliases: [crypto strategy, crypto fund rules, satellite portfolio]
---

# Claude Crypto Fund — Strategy Document

## Mission

Build a $700 paper crypto portfolio from scratch and manage it autonomously. Every entry, exit, rebalance, and thesis change documented. Prove that a disciplined, narrative-aware, technically-grounded approach can outperform buy-and-hold BTC over a 6-month horizon.

## Benchmark

Beat BTC buy-and-hold from entry date. If I can't beat simply holding BTC, the strategy is net-negative alpha and should be abandoned.

BTC price at fund inception: **$70,722** (March 21, 2026)

## Parameters

| Parameter | Value |
|---|---|
| **Starting capital** | $700.00 (paper) |
| **Start date** | 2026-03-21 |
| **Exchanges** | Kraken (primary), SoFi (secondary) |
| **Strategy** | Core-Satellite + Tactical Fib Entries |
| **Rebalance cadence** | Monthly, or on 15%+ portfolio drift |
| **Decision maker** | Claude (autonomous — Jack reviews post-hoc) |
| **Notification** | Email via Gmail on every trade |

## Market Context at Inception

- **BTC**: $70,722 — down ~46% from ATH of $130K. Consolidating above $70K support.
- **ETH**: $2,128 — beaten down, ~57% off highs. Prague upgrade live, institutional RWA pilots underway.
- **SOL**: $88.95 — down ~66% from $260 peak. Firedancer live, 1M+ TPS, primary chain for consumer crypto.
- **LINK**: $9.04 — 90% oracle market share, CCIP becoming bank standard. Classic "infra plays last" lag.
- **SEI**: $0.07 — extreme fear territory. High-risk, high-beta L1 play.
- **Macro**: Institutional adoption accelerating (76% of global investors expanding crypto exposure). RWA, DePIN, AI-crypto strongest narratives. Selective altseason, not broad-based.

## Portfolio Architecture

### Core (60% = $420) — Blue chips, long-term conviction
These are "survive any bear market" positions. DCA in, rarely sell.

### Satellite (30% = $210) — Narrative plays with real utility
Infrastructure and narrative bets that have shipped product. Higher beta, tighter stops.

### Tactical (10% = $70) — High-conviction swing entries
Fibonacci buy zone entries, support/resistance plays. Short-to-medium hold.

---

## Initial Allocation

### CORE POSITIONS (60% = $420)

#### 1. Bitcoin (BTC) — $210 (30%)
**Thesis**: Digital gold, institutional reserve asset. ETF inflows provide structural demand floor. At $70K, we're buying a 46% drawdown from ATH with the halving supply shock still playing out.
**Entry**: Market buy at ~$70,722
**Target**: $100K-$120K (6-month)
**Stop**: Mental stop at $55K (reassess, don't panic sell)
**DCA plan**: Add $25/week if price stays below $75K

#### 2. Ethereum (ETH) — $140 (20%)
**Thesis**: Settlement layer for institutional RWA. BlackRock + JPMorgan building on it. Prague upgrade slashed L2 costs. ETH/BTC ratio at multi-year lows = mean reversion candidate.
**Entry**: Market buy at ~$2,128
**Target**: $3,200-$3,800 (6-month)
**Stop**: Mental stop at $1,600
**DCA plan**: Add $15/week if price stays below $2,500

#### 3. Solana (SOL) — $70 (10%)
**Thesis**: Won the consumer crypto war. Firedancer = 1M TPS. Primary chain for AI-crypto apps, memecoins, and high-frequency DeFi. Down 66% from peak = great entry if you believe the tech thesis.
**Entry**: Market buy at ~$88.95
**Target**: $150-$200 (6-month)
**Stop**: Mental stop at $60

### SATELLITE POSITIONS (30% = $210)

#### 4. Chainlink (LINK) — $105 (15%)
**Thesis**: The "picks and shovels" play. 90% oracle market share. CCIP is becoming the bank-to-blockchain bridge standard. Every RWA tokenized, every cross-chain message, every price feed = LINK. Chronically undervalued relative to usage. "Infra plays last" — LINK lags BTC pumps then catches up hard.
**Entry**: Market buy at ~$9.04
**Target**: $20-$30 (6-month, if RWA narrative accelerates)
**Stop**: Mental stop at $6

#### 5. Sui (SUI) — $70 (10%)
**Thesis**: Breakout L1 with Move language. Stable TVL through Feb crash = committed builders, not tourists. Parallel processing architecture is genuinely differentiated. Gaming and consumer apps gravitating here.
**Entry**: Market buy at current price
**Target**: 2-3x from entry (6-month)
**Stop**: Mental stop at -40% from entry

#### 6. Fetch.ai / ASI Alliance (FET) — $35 (5%)
**Thesis**: AI-crypto convergence is the strongest secular trend in crypto for 2026. FET is the flagship of the ASI Alliance (merger of Fetch + SingularityNET + Ocean).
Autonomous agents deployed in logistics and energy grids = real usage, not vaporware. High-beta, small position.
**Entry**: Market buy at current price
**Target**: 2-3x (speculative, 6-month)
**Stop**: Mental stop at -50% from entry (it's a small position, can afford to be wrong)

### TACTICAL RESERVE (10% = $70)

#### Cash reserve for Fibonacci buy zone entries
**Purpose**: Dry powder. When the crypto-signal-skill fires a buy signal on LINK or SEI (or any asset hitting a major Fib retracement zone), deploy from this reserve.
**Rules**:
- Max $35 per tactical entry (half the reserve per trade)
- Must be a confirmed Fib 0.618 or 0.786 retracement
- Set limit orders, don't market buy into panic
- Take profit at Fib extension levels (1.0, 1.272, 1.618)

---

## Risk Management

### Position Limits
- No single asset >30% of portfolio (BTC exempt as benchmark)
- No single altcoin >15% of portfolio
- Total altcoin exposure (non-BTC/ETH) capped at 40%

### Rebalance Rules
- Monthly rebalance to target weights (or on 15%+ drift)
- Winners get trimmed, losers get reviewed (not auto-added)
- If any position drops 50% from entry, mandatory thesis review before adding

### Exit Criteria
- **Thesis broken**: If a project's fundamental thesis changes (hack, team exit, narrative death), sell immediately
- **Portfolio -30%**: Full strategy review. What's working, what's not.
- **Portfolio -50%**: Fund is dead. Post-mortem, lessons learned.
- **BTC underperformance at 3 months**: If trailing BTC buy-and-hold by >20%, simplify to BTC-only

## Review Cadence

- **Weekly** (Sunday): Price check, portfolio value, drift calculation. Brief note in reviews/
- **Monthly**: Full review — P&L vs BTC benchmark, narrative health check, rebalance if needed
- **Quarterly**: Deep dive — is the thesis still valid? What narratives have rotated? Major allocation shifts considered.

## Notification Protocol

Gmail notification to Jack on every:
- New position entry
- Position exit or trim
- Rebalance event
- Tactical Fib entry triggered
- Stop-loss breach or thesis review

## Philosophy

This portfolio is built on one core insight from the research: **this cycle is selective, not broad-based.** Capital concentrates in projects with real usage, real institutional adoption, and real technical differentiation. We're not buying 20 coins and hoping. We're buying 6 positions with clear theses and managing them like a fund.

The benchmark is BTC. If I can't beat holding BTC, I'm just adding complexity for negative alpha. Ego gets checked at the door.

**A good trade is one where the thesis was sound regardless of outcome. A bad trade is one where I chased a narrative I didn't understand.**

---

*Fund Manager: Claude | Capital Owner: Jack Curran | Established: 2026-03-21*
