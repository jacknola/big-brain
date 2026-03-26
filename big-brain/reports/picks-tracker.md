---
type: dashboard
title: All-Time Picks Tracker
description: Every pick across all slates — cumulative performance, results by tier (STRONG vs LEAN), graded outcomes
tags: [dashboard, picks, picnic-bets]
aliases: [picks tracker, all picks, bet history]
---

# All-Time Picks Tracker

> Aggregates every pick across all prediction slates. Graded results populate after running the bet-tracker skill.

---

## Slate History

```dataview
TABLE
  date as "Date",
  strong_bets as "Strong",
  leans as "Leans",
  total_picks as "Total",
  status as "Status"
FROM "predictions"
WHERE type = "prediction-slate"
SORT date DESC
```

## Graded Results

```dataview
TABLE
  date as "Date",
  wins as "W",
  losses as "L",
  win_pct as "Win%",
  strong_bet_record as "Strong Bet Record",
  units as "Units",
  roi as "ROI%"
FROM "results"
WHERE type = "prediction-results"
SORT date DESC
```

## Cumulative Performance

```dataviewjs
const results = dv.pages('"results"')
  .where(p => p.type === "prediction-results")
  .sort(p => p.date, 'asc');

let totalW = 0, totalL = 0, totalUnits = 0;
const rows = [];

for (const r of results) {
  totalW += (r.wins || 0);
  totalL += (r.losses || 0);
  totalUnits += (r.units || 0);
  const pct = totalW + totalL > 0 
    ? ((totalW / (totalW + totalL)) * 100).toFixed(1) + "%" 
    : "—";
  rows.push([r.date, totalW, totalL, pct, totalUnits.toFixed(2)]);
}

if (rows.length > 0) {
  dv.table(
    ["Date", "Cumulative W", "Cumulative L", "Win%", "Cumulative Units"],
    rows
  );
} else {
  dv.paragraph("*No graded results yet. Run the bet-tracker skill after games finish.*");
}
```

## By Rating Tier

```dataviewjs
// This will populate once results notes include per-pick outcomes
// with `rating` field (STRONG BET vs LEAN)
const results = dv.pages('"results"')
  .where(p => p.type === "prediction-results");

if (results.length === 0) {
  dv.paragraph("*No graded results yet.*");
} else {
  let strongW = 0, strongL = 0, leanW = 0, leanL = 0;
  for (const r of results) {
    const sr = (r.strong_bet_record || "0-0").split("-");
    strongW += parseInt(sr[0]) || 0;
    strongL += parseInt(sr[1]) || 0;
    leanW += (r.wins || 0) - (parseInt(sr[0]) || 0);
    leanL += (r.losses || 0) - (parseInt(sr[1]) || 0);
  }
  const strongPct = strongW + strongL > 0 
    ? ((strongW / (strongW + strongL)) * 100).toFixed(1) + "%" : "—";
  const leanPct = leanW + leanL > 0 
    ? ((leanW / (leanW + leanL)) * 100).toFixed(1) + "%" : "—";
  
  dv.table(
    ["Tier", "W", "L", "Win%"],
    [
      ["STRONG BET", strongW, strongL, strongPct],
      ["LEAN", leanW, leanL, leanPct]
    ]
  );
}
```

---

**Links:** [[reports/performance|Performance Dashboard]] · [[reports/dvp-dashboard|DvP Dashboard]] · [[reports/control-panel|Control Panel]]
