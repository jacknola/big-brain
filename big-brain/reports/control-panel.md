---
type: dashboard
title: Picnic Bets Control Panel
description: Navigation hub for daily betting workflow — quick actions, links to all dashboards, latest slate/results summary, season stats
tags: [dashboard, control, picnic-bets]
aliases: [control panel, betting dashboard, main dashboard]
---

# Picnic Bets Control Panel

> Quick actions and navigation for your daily betting workflow.

---

## Quick Actions

> **How to use:** Click a button below, or use Templater hotkey (`Alt+E`) on a template to generate a new note.

### New Daily Slate
Create today's prediction note from template:
`Cmd+P` → "Templater: Create new note from template" → select `daily-slate`

### Grade Results  
Create a results note for grading:
`Cmd+P` → "Templater: Create new note from template" → select `daily-results`

---

## Navigation

| Dashboard | Description |
|-----------|-------------|
| [[reports/performance\|Performance]] | Dataview rollup of W/L, ROI, units |
| [[reports/picks-tracker\|Picks Tracker]] | Every pick across all slates |
| [[reports/dvp-dashboard\|DvP Dashboard]] | Defense vs Position analysis |

## Latest Slate

```dataviewjs
const slate = dv.pages('"predictions"')
  .where(p => p.type === "prediction-slate")
  .sort(p => p.date, 'desc')
  .first();

if (slate) {
  dv.paragraph(`**${slate.date}** — ${slate.total_picks} picks (${slate.strong_bets} strong, ${slate.leans} leans) — *${slate.status}*`);
  dv.paragraph(`→ [[${slate.file.path}|Open Slate]]`);
} else {
  dv.paragraph("*No slates yet.*");
}
```

## Latest Results

```dataviewjs
const result = dv.pages('"results"')
  .where(p => p.type === "prediction-results")
  .sort(p => p.date, 'desc')
  .first();

if (result) {
  dv.paragraph(`**${result.date}** — ${result.wins}W-${result.losses}L (${result.win_pct}%) — ${result.units > 0 ? "+" : ""}${result.units}u`);
  dv.paragraph(`→ [[${result.file.path}|Open Results]]`);
} else {
  dv.paragraph("*No graded results yet.*");
}
```

## Season at a Glance

```dataviewjs
const results = dv.pages('"results"')
  .where(p => p.type === "prediction-results");

if (results.length === 0) {
  dv.paragraph("*Grade your first night to see stats here.*");
} else {
  const w = results.values.reduce((a, r) => a + (r.wins || 0), 0);
  const l = results.values.reduce((a, r) => a + (r.losses || 0), 0);
  const u = results.values.reduce((a, r) => a + (r.units || 0), 0);
  const pct = w + l > 0 ? ((w / (w + l)) * 100).toFixed(1) : "0";
  const slates = dv.pages('"predictions"').where(p => p.type === "prediction-slate").length;
  
  dv.table(
    ["Metric", "Value"],
    [
      ["Slates Run", slates],
      ["Total Record", `${w}-${l} (${pct}%)`],
      ["Net Units", `${u > 0 ? "+" : ""}${u.toFixed(2)}u`],
      ["Days Tracked", results.length]
    ]
  );
}
```

---

## Workflow Reminder

1. **Pre-game:** Run `nba-lineup-checker` → Run predictions → Push to Obsidian + Notion
2. **Post-game:** Grade results with `bet-tracker` → Save to Obsidian + Notion
3. **Review:** Check DvP dashboard for matchup patterns → Refine strategy

---

**Links:** [[predictions/|All Slates]] · [[results/|All Results]] · [[templates/|Templates]]
