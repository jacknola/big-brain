---
type: dashboard
title: Prediction Platform Dashboard
description: Live performance dashboard — recent slates, W/L records, rolling 7-day stats, strong bet track record, monthly rollup via Dataview
tags: [dashboard, performance, picnic-bets]
aliases: [performance dashboard, prediction stats, win-loss tracker]
---

# Claude Prediction Platform — Dashboard

> This page uses Dataview queries to pull live stats from your prediction and result notes. Install the Dataview plugin for these to render.

---

## Recent Slates

```dataview
TABLE strong_bets as "Strong", leans as "Leans", total_picks as "Total", status
FROM "predictions"
WHERE type = "prediction-slate"
SORT date DESC
LIMIT 14
```

## Recent Results

```dataview
TABLE wins as "W", losses as "L", win_pct as "Win%", units as "Units", roi as "ROI%"
FROM "results"
WHERE type = "prediction-results"
SORT date DESC
LIMIT 14
```

## Rolling Performance (Last 7 Days)

```dataview
TABLE sum(wins) as "Wins", sum(losses) as "Losses", round(sum(wins)/(sum(wins)+sum(losses))*100, 1) as "Win%", round(sum(units), 2) as "Units"
FROM "results"
WHERE type = "prediction-results" AND date >= date(today) - dur(7 days)
```

## Strong Bet Track Record

```dataview
TABLE strong_bet_record as "Record", date
FROM "results"
WHERE type = "prediction-results" AND strong_bet_record != "0-0"
SORT date DESC
LIMIT 20
```

## By Month

```dataview
TABLE length(rows) as "Days Tracked", sum(rows.wins) as "W", sum(rows.losses) as "L", round(sum(rows.units), 2) as "Units"
FROM "results"
WHERE type = "prediction-results"
GROUP BY dateformat(date, "yyyy-MM") as "Month"
SORT key DESC
```

---

## Quick Links

- [[reports/control-panel|Control Panel]]
- [[reports/dvp-dashboard|DvP Dashboard]]
- [[reports/picks-tracker|Picks Tracker]]
- [[templates/daily-slate|New Slate Template]]
- [[templates/daily-results|New Results Template]]
