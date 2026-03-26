---
type: dashboard
title: Defense vs Position Dashboard
description: DvP matchup analysis — tracks which defensive matchups are soft/tough, pick distribution by DvP zone, and prop-type breakdowns
tags: [dashboard, dvp, matchups, picnic-bets]
aliases: [dvp dashboard, defense vs position, matchup analysis]
---


# Defense vs Position Dashboard

> Tracks DvP matchup data across all slates. Shows which positional matchups we're exploiting and how they perform.

---

## Tonight's DvP Matchups

```dataviewjs
const today = dv.date("today").toFormat("yyyy-MM-dd");
const slate = dv.pages('"predictions"')
  .where(p => p.type === "prediction-slate")
  .sort(p => p.date, 'desc')
  .first();

if (!slate) {
  dv.paragraph("*No prediction slates found.*");
} else {
  dv.header(3, `Latest Slate: ${slate.date}`);
  
  // Read the file content to extract DvP section
  const content = await dv.io.load(slate.file.path);
  const dvpMatch = content.match(/## DvP Highlights[\s\S]*?(?=\n## |$)/);
  
  if (dvpMatch) {
    dv.paragraph(dvpMatch[0].replace("## DvP Highlights", "").trim());
  } else {
    dv.paragraph("*No DvP section found in latest slate.*");
  }
}
```

## DvP Picks Breakdown (All Time)

```dataviewjs
// Parse all prediction slates and extract picks with DvP rankings
const slates = dv.pages('"predictions"')
  .where(p => p.type === "prediction-slate")
  .sort(p => p.date, 'desc');

const allPicks = [];

for (const slate of slates) {
  const content = await dv.io.load(slate.file.path);
  
  // Parse Strong Bets and Leans tables
  const tableRegex = /\| (\w[\w\s]+?)\s*\|\s*(\w{2,3})\s*\|\s*(\w{2,3})\s*\|\s*(\w[\w+]*)\s*\|\s*([\d.]+)\s*\|\s*(OVER|UNDER)\s*\|\s*([\d.]+)%?\s*\|\s*([\d.]+)\s*\|\s*(\d+)\s*\|/g;
  
  let match;
  while ((match = tableRegex.exec(content)) !== null) {
    const [_, player, team, opp, prop, line, dir, edge, kelly, dvp] = match;
    if (player === "Player" || player === "-----") continue;
    allPicks.push({
      date: slate.date,
      player: player.trim(),
      team, opp, prop, line: parseFloat(line),
      direction: dir, edge: parseFloat(edge),
      kelly: parseFloat(kelly), dvp: parseInt(dvp),
      tier: content.indexOf(match[0]) < content.indexOf("## Leans") ? "STRONG" : "LEAN"
    });
  }
}

if (allPicks.length === 0) {
  dv.paragraph("*No picks with DvP data found yet.*");
} else {
  // DvP distribution
  const soft = allPicks.filter(p => p.dvp >= 20);
  const neutral = allPicks.filter(p => p.dvp >= 10 && p.dvp < 20);
  const tough = allPicks.filter(p => p.dvp < 10);
  
  dv.table(
    ["DvP Zone", "Range", "# Picks", "Avg Edge%", "Avg Kelly"],
    [
      ["🟢 Soft", "20-30", soft.length, 
        soft.length > 0 ? (soft.reduce((a,p) => a + p.edge, 0) / soft.length).toFixed(1) + "%" : "—",
        soft.length > 0 ? (soft.reduce((a,p) => a + p.kelly, 0) / soft.length).toFixed(3) : "—"],
      ["🟡 Neutral", "10-19", neutral.length,
        neutral.length > 0 ? (neutral.reduce((a,p) => a + p.edge, 0) / neutral.length).toFixed(1) + "%" : "—",
        neutral.length > 0 ? (neutral.reduce((a,p) => a + p.kelly, 0) / neutral.length).toFixed(3) : "—"],
      ["🔴 Tough", "1-9", tough.length,
        tough.length > 0 ? (tough.reduce((a,p) => a + p.edge, 0) / tough.length).toFixed(1) + "%" : "—",
        tough.length > 0 ? (tough.reduce((a,p) => a + p.kelly, 0) / tough.length).toFixed(3) : "—"]
    ]
  );
  
  dv.header(3, "All Picks by DvP Rank");
  dv.table(
    ["Date", "Player", "Prop", "Line", "Dir", "DvP", "Edge%", "Tier"],
    allPicks.map(p => [
      p.date, p.player, p.prop, p.line, p.direction, 
      p.dvp, p.edge + "%", p.tier
    ])
  );
}
```

## DvP by Prop Type

```dataviewjs
const slates = dv.pages('"predictions"')
  .where(p => p.type === "prediction-slate");

const picks = [];
for (const slate of slates) {
  const content = await dv.io.load(slate.file.path);
  const tableRegex = /\| (\w[\w\s]+?)\s*\|\s*(\w{2,3})\s*\|\s*(\w{2,3})\s*\|\s*(\w[\w+]*)\s*\|\s*([\d.]+)\s*\|\s*(OVER|UNDER)\s*\|\s*([\d.]+)%?\s*\|\s*([\d.]+)\s*\|\s*(\d+)\s*\|/g;
  let match;
  while ((match = tableRegex.exec(content)) !== null) {
    const [_, player, team, opp, prop, line, dir, edge, kelly, dvp] = match;
    if (player === "Player") continue;
    picks.push({ prop: prop.trim(), dvp: parseInt(dvp), edge: parseFloat(edge) });
  }
}

if (picks.length > 0) {
  const byProp = {};
  for (const p of picks) {
    if (!byProp[p.prop]) byProp[p.prop] = { count: 0, totalEdge: 0, totalDvp: 0 };
    byProp[p.prop].count++;
    byProp[p.prop].totalEdge += p.edge;
    byProp[p.prop].totalDvp += p.dvp;
  }
  
  dv.table(
    ["Prop Type", "# Picks", "Avg DvP Rank", "Avg Edge%"],
    Object.entries(byProp)
      .sort((a, b) => b[1].count - a[1].count)
      .map(([prop, data]) => [
        prop, data.count,
        (data.totalDvp / data.count).toFixed(0),
        (data.totalEdge / data.count).toFixed(1) + "%"
      ])
  );
} else {
  dv.paragraph("*No data yet.*");
}
```

---

**Links:** [[reports/performance|Performance Dashboard]] · [[reports/picks-tracker|Picks Tracker]] · [[reports/control-panel|Control Panel]]
