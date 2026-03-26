---
type: setup-guide
tags: [picnic-bets, obsidian, setup]
---

# Picnic Bets v3 — Obsidian Integration

## Quick Start (5 minutes)

### 1. Copy into your vault

Copy the contents of this folder into your Obsidian vault (or symlink if using the Developer Vault strategy):

```bash
# Option A: Copy directly into n8n-sports-betting
cp -r obsidian-picnic-bets/* ~/Cowork/n8n-sports-betting/

# Option B: Symlink into a Developer Vault
ln -s ~/Cowork/n8n-sports-betting ~/Developer-Vault/n8n-sports-betting
```

### 2. Backfill historical data

If you have existing predictions in CSV:

```bash
cd ~/Cowork/n8n-sports-betting
python3 scripts/csv_to_obsidian.py \
  --csv results/tracking/predictions.csv \
  --output-dir .
```

This generates one markdown note per day in `predictions/` and `results/`.

### 3. Install required plugins

Open Obsidian Settings > Community Plugins > Browse:

- **Dataview** (required for the performance dashboard)
- **Templater** (required for the daily-slate and daily-results templates)
- **File Explorer++** (recommended, hide non-markdown files)

### 4. Configure Templater

Settings > Templater > Template folder location: `templates`

Then you can create a new slate with: Ctrl/Cmd+P > "Templater: Create new note from template" > daily-slate

### 5. File exclusions (if vault = repo)

Settings > Files & Links > Excluded Files:

```
node_modules/
.git/
__pycache__/
*.pyc
/.*\.csv/
/.*\.pkl/
/.*\.joblib/
venv/
.venv/
```

## File Structure

```
predictions/         ← one note per slate day
  2026-03-20.md
results/             ← one note per graded day
  2026-03-20.md
reports/
  performance.md     ← Dataview dashboard (live queries)
templates/
  daily-slate.md     ← Templater template for new slates
  daily-results.md   ← Templater template for grading
scripts/
  csv_to_obsidian.py ← backfill tool
```

## Daily Workflow

1. **Pre-game:** Run the model, create today's slate note (use Templater or let the pipeline generate it)
2. **Post-game:** Grade results, create results note
3. **Anytime:** Open `reports/performance.md` for live Dataview dashboard

## Automation Ideas

- **n8n workflow**: After `run_full_slate.py` completes, trigger `csv_to_obsidian.py` to auto-generate the day's slate note
- **Obsidian Daily Notes**: Set predictions/ as your daily notes folder so a new slate is created each day
- **Scheduled task**: Use Claude's schedule skill to run backfill nightly
