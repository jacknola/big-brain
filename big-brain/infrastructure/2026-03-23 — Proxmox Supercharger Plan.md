---
date: 2026-03-23
type: research
description: Proxmox PVE server strategy — replace $30-50/mo paid services, $1k/mo passive income target, FastAPI SaaS, n8n workflows, GPU passthrough for local inference
tags:
  - infrastructure
  - proxmox
  - passive-income
  - financial-freedom
aliases: [proxmox plan, server strategy, self-hosting plan, homelab]
---

# Proxmox Supercharger Plan

> [!abstract] Summary
> Research on how to leverage our PVE server to replace paid services, generate income, and accelerate the [[financial freedom]] goal. Sourced from Perplexity (2026-03-23).

## Current PVE State

| CT/VM | Name | Status | Purpose |
|-------|------|--------|---------|
| 100 | pulse | running | Monitoring |
| 102 | pihole | running | DNS ad-blocking |
| 108 | jellyfin | running | Media + **Tailscale + picnic-bot** |
| 107 | openwebui | stopped | Local LLM UI (50G, 88% full — cleanup candidate) |
| 101 | ollama | stopped | Local LLM inference |
| 200 | docker-sports | stopped | Sports data infra (128G) |
| 112 | pve-docker | stopped | Generic Docker (128G) |

**Tailscale mesh:** Mac (`100.121.35.109`) ↔ PVE CT 108 (`100.91.254.118`) — ==verified working==

---

## 1. Replace Paid Services (Save Money)

> [!tip] Monthly savings: $30-50/month potential

| Service | Replaces | Savings | Container Sizing |
|---------|----------|---------|-----------------|
| Vaultwarden | Bitwarden Premium | $10/mo | 2 vCPU, 2GB RAM, 10GB |
| AdGuard/Pihole | NextDNS (already running!) | $5/mo | ✅ Already have CT 102 |
| TrueNAS/NAS | Google Drive / Backblaze | $15/mo | 4 vCPU, 8GB RAM |
| Self-hosted email relay | Gmail premium features | $5-15/mo | 2 vCPU, 2GB RAM |

## 2. Income-Generating Services

> [!important] This is where PVE directly accelerates financial freedom

### Picnic Picks Subscription Bot — $1k/mo target
- **100 subscribers × $9.99/mo = ~$1,000/mo passive**
- Bot runs on CT 108 (always-on, systemd)
- Free tier on Telegram public channel → build track record
- Paid tier via Stripe/Whop → full card + parlays
- Container: 2 vCPU, 4GB RAM, 20GB disk

### FastAPI SaaS (Predictions API)
- Charge for API access to prediction engine
- $10-20/mo per subscriber for programmatic access
- Expose via Tailscale Funnel → public HTTPS endpoint
- Container: 4 vCPU, 8GB RAM, 20GB disk

### n8n Workflow Automation
- Already have n8n-docker on PVE
- Automate client workflows as a service ($15/mo)
- Internal: orchestrate our 7 cron jobs reliably

### SaaS Templates / Digital Products
- Sell Proxmox setup scripts, n8n workflows on Gumroad
- Prediction pipeline as a template ($50-100/sale)
- "How I built a sports betting AI" content → Medium/YouTube

## 3. AI/ML on Proxmox

> [!note] GPU passthrough is the unlock for local inference

### GPU Passthrough (Future)
- Add an RTX 3060/4060 to PVE
- Passthrough to VM for Ollama/llama.cpp
- Replace OpenAI API costs: saves $100-500/mo for heavy use
- 7B models run at 50+ tokens/sec on RTX 3060
- VM sizing: 8 vCPU, 16GB RAM + GPU

### Current (No GPU)
- CPU inference with Ollama (VM 101, stopped) — slow but functional
- Use Claude API for quality, local for bulk/cheap tasks
- OpenWebUI (VM 107) provides chat interface — needs cleanup first

### Best Practices for ML on LXC
- Use unprivileged LXCs for isolation
- 4-8 vCPU, 16GB RAM, 50GB disk for inference
- `vm.max_map_count=262144` in sysctl for ML workloads
- Terraform/OpenTofu for reproducible LXC provisioning

## 4. Architecture Recommendations

### Container/VM Layout (Target State)

| CT/VM | Name | Purpose | vCPU | RAM | Disk |
|-------|------|---------|------|-----|------|
| 100 | pulse | Monitoring | 2 | 2GB | 4GB |
| 102 | pihole | DNS filtering | 1 | 1GB | 2GB |
| 108 | picnic-bot | **Bot + Tailscale + Scheduler** | 2 | 4GB | 20GB |
| NEW | fastapi | **Predictions API (public)** | 4 | 8GB | 20GB |
| NEW | n8n | **Workflow automation** | 2 | 4GB | 20GB |
| 101 | ollama | Local LLM (when needed) | 4 | 8GB | 32GB |

### Cleanup Candidates
- **VM 107 (openwebui):** 50G, 88% full, stopped → delete or shrink
- **VM 112 (pve-docker):** 128G total, stopped → delete if unused
- **VM 200 (docker-sports):** 128G, 6% used → repurpose or delete

### Reliability
- **Systemd** for all services (bot, FastAPI, n8n)
- **Proxmox Backup Server** for automated CT/VM backups
- **Netdata/Prometheus** for monitoring (CT 100 pulse?)
- **Git-based configs:** `/etc/pve/lxc/*.conf` in version control

## 5. Passive Income Roadmap

> [!success] Phase 1: $0 → $500/mo (Now → 3 months)
> 1. Ship picnic-bot on PVE (Telegram + Discord)
> 2. Build free tier following on Telegram/X
> 3. Launch paid tier at $9.99/mo
> 4. Target: 50 paid subscribers

> [!success] Phase 2: $500 → $2k/mo (3-6 months)
> 1. Add predictions API as SaaS ($15-20/mo tier)
> 2. Scale to 100+ Telegram/Discord subscribers
> 3. Content marketing (Medium articles, X threads)
> 4. Gumroad: sell pipeline templates + Proxmox setup guides

> [!success] Phase 3: $2k → $5k/mo (6-12 months)
> 1. GPU upgrade → local inference (cut API costs)
> 2. Expand to NFL/MLB props (same engine, new data)
> 3. Premium tier with AI chat ($25/mo)
> 4. Affiliate deals with sportsbooks

## 6. Kalshi Prediction Market Bot

> [!important] Existing `kalshi-agents` platform + your NBA model = real edge

### Where the Edge Is
- **Sports markets (highest edge):** NFL/NBA/UFC drove majority of Kalshi's $9-10B 2025 volume. Weekly sports volumes hit $100M+
- **Economics:** CPI, Fed rates — cross-reference CME FedWatch against Kalshi prices for mispricings
- **Weather:** Compare NOAA forecasts vs. Kalshi prices (e.g., 90% rain chance but YES at 70¢)
- **Cross-platform arb:** Kalshi vs. Azuro/Polymarket — 6-8% risk-free pre-fees on identical events

### Profitable Strategies
1. **Your NBA model → Kalshi sports contracts.** Your XGBoost/LightGBM ensemble already detects edge. Port predictions to Kalshi NBA contracts.
2. **Cross-market arbitrage.** Scan Kalshi vs. other prediction markets for price gaps. Automated bot on PVE runs 24/7.
3. **Market making + maker rebates.** Provide liquidity in sports markets for 20-120% APY yields.
4. **Mispriced odds detection.** Use external data (NOAA, FedWatch, economic calendars) to find contracts priced wrong.
5. **Bias exploitation.** Retail traders are wrong 85-90% of the time — trade against crowd biases in weather/politics.

### Realistic Numbers
- **Starting capital:** $1K-10K for testing, scale to $50K+
- **ROI:** 15-30% annualized for algo traders with real edge. Arb locks 6-8% per trade.
- **85-90% of retail traders lose money** — the edge goes to those with models and automation

### How to Deploy on PVE
- Bot runs on CT 108 alongside picnic-bot (or separate container)
- Bankroll agent (already built) approves all trades
- RSA key auth already configured
- Always-on execution — never miss a market movement
- Add alerts to Telegram for trade notifications

### Data Sources for Edge
- Kalshi historical data + resolution patterns
- NOAA (weather), FiveThirtyEight (politics), CME FedWatch (economics)
- Cross-platform price feeds (Polymarket, Azuro)
- Your existing NBA prediction pipeline

## 7. Multi-Model AI Orchestration

> [!tip] Use different AI models for different tasks based on cost/speed/quality tradeoffs

### Architecture: Model Router on PVE

```mermaid
graph TD
    A[Task Router] --> B{Task Type?}
    B -->|Complex reasoning| C[Claude API - Opus/Sonnet]
    B -->|Bulk processing| D[Ollama on PVE - Llama 3]
    B -->|Embeddings| E[Google Gemini - embedding-001]
    B -->|Web search| F[Perplexity API]
    B -->|Code generation| G[Claude or local CodeLlama]
    B -->|Image analysis| H[Google Cloud Vision]
```

### What Each Model Does Best

| Task | Model | Where | Cost |
|------|-------|-------|------|
| Vault AI chat (quality) | Claude Sonnet/Opus | API | $3-15/M tokens |
| Bulk note summarization | Ollama Llama 3 8B | PVE local | Free |
| Vault embeddings | Gemini embedding-001 | Google Cloud | ~Free tier |
| Pre-game research | Perplexity sonar-pro | API | $5/1K searches |
| Content curation (picks) | Claude Haiku | API | $0.25/M tokens |
| OCR/image analysis | Google Cloud Vision | GCP | Free tier |
| Code review/generation | Claude Sonnet | API | $3/M tokens |
| Cheap classification | Ollama Phi-3 | PVE local | Free |

### Ollama on PVE (VM 101)
- Already have VM 101 (ollama, 32G disk, stopped)
- Start it for bulk/cheap tasks: summarization, classification, simple Q&A
- No GPU = slow (CPU inference), but fine for batch processing
- Models: Llama 3 8B, Phi-3, Mistral 7B — all run on CPU with 8GB RAM

### Google Cloud Free Tier
- **Gemini API:** Already using for vault embeddings (768-dim)
- **Cloud Functions:** 2M invocations/mo free — use for lightweight webhooks
- **BigQuery:** 1TB/mo free queries — store/analyze prediction history
- **Cloud Run:** 2M requests/mo free — host public picks API
- **Vertex AI:** Some free tier for model serving

### Implementation
The picnic-bot on PVE can route tasks to different models:
```python
async def smart_route(task: str, content: str) -> str:
    if task == "chat":          return await claude_api(content)      # Quality
    elif task == "summarize":   return await ollama_local(content)    # Free
    elif task == "embed":       return await gemini_embed(content)    # Cheap
    elif task == "research":    return await perplexity(content)      # Web
```

## Related Notes

- [[infrastructure/Tailscale Mesh Setup]]
- [[picnic-bets-final/docs/superpowers/specs/2026-03-21-picnic-picks-distribution-design]]
- [[investing/DCA Strategy]]
