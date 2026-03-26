---
date: 2026-03-23
type: content
description: Blog post draft — Obsidian vault + prediction engine + Proxmox bot + Tailscale mesh VPN, Telegram interface for vault access from anywhere
tags:
  - content-creation
  - infrastructure
  - ai
  - building-in-public
aliases: [second brain post, building in public, ai agent blog]
status: draft
---

# I Connected My AI Agent to My Second Brain — Here's How

> [!abstract] TL;DR
> I built a system where I can text my AI assistant from anywhere and it reads/writes to my Obsidian vault, runs my sports betting prediction engine, and manages 7 automated jobs — all running on a $200 home server connected through a mesh VPN.

## The Problem

I've been building an increasingly complex personal automation stack:
- An **Obsidian vault** as my second brain (500+ notes, semantic search, AI-powered)
- A **sports betting prediction engine** (XGBoost + LightGBM ensemble, 58.8% win rate on best category)
- **7 automated cron jobs** (morning briefings, crypto scanners, NBA predictions, grading)
- **AI agents** (Claude, Gemini) that can read and write to my vault

But it was all trapped on my MacBook. If the laptop was closed, nothing worked. I couldn't capture a quick thought from my phone. The automation only automated things when I was sitting at my desk.

## The Solution: Tailscale + Proxmox + Telegram Bot

### The Architecture

```
Phone (anywhere)
  → Telegram message
    → Bot on Proxmox (always-on home server)
      → Tailscale mesh VPN
        → Mac (Obsidian vault + prediction engine)
```

**Three components:**
1. **Tailscale** — Mesh VPN connecting my Mac and Proxmox server with zero config. No port forwarding, no exposed services, encrypted end-to-end.
2. **Proxmox VE** — My home server running Linux containers. The bot lives here because it's always on (unlike my laptop).
3. **Telegram Bot** — The interface. Send a message, get a response. Commands + free-text AI chat.

### What It Can Do

| Command | What happens |
|---------|-------------|
| `/note buy groceries` | Creates a timestamped note in my Obsidian inbox |
| `/search calibration drift` | Semantic search across 500+ vault notes using pgvector |
| `/slate` | Triggers my NBA prediction engine and returns today's picks |
| `/status` | Health check of all connected services |
| Any text message | AI chat (Gemini) with vault context — it searches my notes and answers with that knowledge |

### The Build (In One Session)

**Phase 0: Mesh Network (20 min)**
- Tailscale was already on my Mac. Installed on Proxmox container.
- Created an HTTP proxy to bridge Obsidian's HTTPS API to plain HTTP over the mesh.
- Verified: PVE can read, write, search, and delete vault notes.

**Phase 1: Bot Skeleton (2 hours)**
- Python project with `python-telegram-bot`, `httpx`, `google-genai`
- Async clients for: Obsidian REST API, Supabase pgvector search, FastAPI prediction engine
- Owner-only auth (only I can use the bot)
- Systemd service — survives server reboots, auto-restarts on crash

**Total lines of code:** ~400. That's it.

### The Key Insight

The magic isn't any single tool. It's the **connections between them:**

- Obsidian REST API + Tailscale = vault access from anywhere
- pgvector + Gemini embeddings = semantic search without touching the laptop
- Telegram + systemd = always-on interface that fits in my pocket
- AI chat + vault context = an assistant that actually knows my stuff

Each piece is simple. The system is powerful.

## What's Next

- **Discord bot** — Same capabilities, richer interface (embeds, threads)
- **Claude API integration** — Higher quality AI responses for complex questions
- **Cron jobs on Proxmox** — Move all 7 scheduled tasks off my Mac so they never miss
- **Tailscale Funnel** — Public HTTPS endpoint for a picks subscription service
- **Kalshi prediction market bot** — Same prediction engine, different market

## The Bigger Picture

I'm building toward financial freedom through automation:
- **Passive income:** Sports betting picks subscription ($9.99/mo target: 100 subscribers = $1k/mo)
- **Cost savings:** Self-hosting replaces $30-50/mo in cloud services
- **Compound knowledge:** Every note, every prediction, every outcome feeds back into the system

The home server cost $200. The software is all open source. The only ongoing cost is API calls (~$5/mo).

**If you're building something similar, the key is: start with what you have and connect the pieces.** You don't need Kubernetes. You don't need a cloud provider. A $200 mini PC, some Python, and free tools get you surprisingly far.

---

*This is part of my building-in-public series. I share the real process — the debugging, the architecture decisions, the actual code. Follow for more.*

## Technical Stack

| Layer | Tool | Purpose |
|-------|------|---------|
| Knowledge base | Obsidian | Second brain, 500+ notes |
| Search | Supabase pgvector + Gemini embeddings | Semantic search over vault |
| Prediction engine | Python + XGBoost + LightGBM | NBA prop predictions |
| Infrastructure | Proxmox VE | Always-on home server |
| Networking | Tailscale | Mesh VPN, zero-config |
| Bot framework | python-telegram-bot | Telegram interface |
| AI | Gemini Flash + Claude (optional) | Vault-aware chat |
| Process mgmt | systemd | Auto-restart, boot persistence |
| Automation | APScheduler | 7 cron jobs |

## Related

- [[infrastructure/2026-03-23 — Proxmox Supercharger Plan]]
- [[picnic-bets-final/docs/superpowers/specs/2026-03-21-picnic-picks-distribution-design]]
