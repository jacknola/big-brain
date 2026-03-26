#!/usr/bin/env python3
"""
csv_to_obsidian.py — Convert predictions.csv into Obsidian markdown notes.

Usage:
    python3 csv_to_obsidian.py [--csv PATH] [--output-dir PATH]

Defaults:
    --csv         results/tracking/predictions.csv
    --output-dir  .  (writes to predictions/ and results/ subdirs)

This script:
1. Reads predictions.csv (the picnic_bets v3 master log)
2. Groups by date
3. Generates a prediction slate note per day (predictions/YYYY-MM-DD.md)
4. Generates a results note per day where grading exists (results/YYYY-MM-DD.md)
"""

import csv
import os
import argparse
from collections import defaultdict
from datetime import datetime


def load_predictions(csv_path):
    """Load and group predictions by date."""
    by_date = defaultdict(list)
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            date = row.get("date", "").strip()
            if date:
                by_date[date].append(row)
    return by_date


def make_table_row(row, include_result=False):
    """Format a single prediction as a markdown table row."""
    cols = [
        row.get("player", ""),
        row.get("team", ""),
        row.get("opp", ""),
        row.get("prop", ""),
        row.get("line", ""),
        row.get("direction", ""),
        row.get("pred", ""),
        row.get("edge", ""),
        row.get("kelly", ""),
        row.get("dvp_rank", row.get("dvp", "")),
        row.get("odds", ""),
    ]
    if include_result:
        cols.extend([
            row.get("actual", ""),
            row.get("result", ""),
            row.get("profit_units", ""),
        ])
    return "| " + " | ".join(str(c) for c in cols) + " |"


def generate_slate(date, picks):
    """Generate a prediction slate markdown note."""
    strong = [p for p in picks if p.get("rating", "").upper() == "STRONG BET"]
    leans = [p for p in picks if p.get("rating", "").upper() == "LEAN"]
    marginal = [p for p in picks if p.get("rating", "").upper() not in ("STRONG BET", "LEAN")]

    header = "| Player | Team | Opp | Prop | Line | Dir | Pred | Edge% | Kelly | DvP | Odds |"
    sep = "|--------|------|-----|------|------|-----|------|-------|-------|-----|------|"

    lines = [
        "---",
        "type: prediction-slate",
        f"date: {date}",
        "engine: picnic_bets_v3",
        f"strong_bets: {len(strong)}",
        f"leans: {len(leans)}",
        f"total_picks: {len(strong) + len(leans)}",
        f"status: {'graded' if any(p.get('result') for p in picks) else 'pending'}",
        "tags: [predictions, nba, picnic-bets]",
        "---",
        "",
        f"# NBA Predictions — {date}",
        "",
        f"**Engine:** picnic_bets v3",
        f"**Total picks:** {len(strong) + len(leans)} ({len(strong)} strong, {len(leans)} leans)",
        "",
        "---",
        "",
        "## Strong Bets",
        "",
        header,
        sep,
    ]
    for p in strong:
        lines.append(make_table_row(p))
    if not strong:
        lines.append("| *None today* | | | | | | | | | | |")

    lines.extend([
        "",
        "## Leans",
        "",
        header,
        sep,
    ])
    for p in leans:
        lines.append(make_table_row(p))
    if not leans:
        lines.append("| *None today* | | | | | | | | | | |")

    lines.extend([
        "",
        "---",
        "",
        f"**Links:** [[results/{date}|Results]] | [[reports/performance|Dashboard]]",
    ])

    return "\n".join(lines)


def generate_results(date, picks):
    """Generate a results markdown note for graded picks."""
    graded = [p for p in picks if p.get("result", "").strip()]
    if not graded:
        return None

    wins = sum(1 for p in graded if p.get("result", "").upper() == "WIN")
    losses = sum(1 for p in graded if p.get("result", "").upper() == "LOSS")
    voids = sum(1 for p in graded if p.get("result", "").upper() == "VOID")
    total = wins + losses
    win_pct = round(wins / total * 100, 1) if total > 0 else 0

    units = 0
    for p in graded:
        try:
            units += float(p.get("profit_units", 0))
        except (ValueError, TypeError):
            pass
    units = round(units, 2)
    roi = round(units / total * 100, 1) if total > 0 else 0

    strong = [p for p in graded if p.get("rating", "").upper() == "STRONG BET"]
    strong_w = sum(1 for p in strong if p.get("result", "").upper() == "WIN")
    strong_l = sum(1 for p in strong if p.get("result", "").upper() == "LOSS")

    leans = [p for p in graded if p.get("rating", "").upper() == "LEAN"]
    lean_w = sum(1 for p in leans if p.get("result", "").upper() == "WIN")
    lean_l = sum(1 for p in leans if p.get("result", "").upper() == "LOSS")

    header = "| Player | Prop | Line | Dir | Pred | Actual | Result | Profit |"
    sep = "|--------|------|------|-----|------|--------|--------|--------|"

    def result_row(p):
        return "| {} | {} | {} | {} | {} | {} | {} | {} |".format(
            p.get("player", ""),
            p.get("prop", ""),
            p.get("line", ""),
            p.get("direction", ""),
            p.get("pred", ""),
            p.get("actual", ""),
            p.get("result", ""),
            p.get("profit_units", ""),
        )

    lines = [
        "---",
        "type: prediction-results",
        f"date: {date}",
        f"wins: {wins}",
        f"losses: {losses}",
        f"voids: {voids}",
        f"win_pct: {win_pct}",
        f"units: {units}",
        f"roi: {roi}",
        f'strong_bet_record: "{strong_w}-{strong_l}"',
        f'lean_record: "{lean_w}-{lean_l}"',
        "tags: [results, nba, picnic-bets]",
        "---",
        "",
        f"# Results — {date}",
        "",
        f"**Record:** {wins}-{losses} ({win_pct}%)",
        f"**Units:** {units:+.2f} | **ROI:** {roi}%",
        "",
        "---",
        "",
        "## Strong Bets",
        "",
        header,
        sep,
    ]
    for p in strong:
        lines.append(result_row(p))
    if not strong:
        lines.append("| *None* | | | | | | | |")

    lines.extend([
        "",
        "## Leans",
        "",
        header,
        sep,
    ])
    for p in leans:
        lines.append(result_row(p))
    if not leans:
        lines.append("| *None* | | | | | | | |")

    lines.extend([
        "",
        "---",
        "",
        f"**Links:** [[predictions/{date}|Slate]] | [[reports/performance|Dashboard]]",
    ])

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Convert predictions.csv to Obsidian notes")
    parser.add_argument("--csv", default="results/tracking/predictions.csv", help="Path to predictions.csv")
    parser.add_argument("--output-dir", default=".", help="Base output directory")
    args = parser.parse_args()

    by_date = load_predictions(args.csv)
    pred_dir = os.path.join(args.output_dir, "predictions")
    results_dir = os.path.join(args.output_dir, "results")
    os.makedirs(pred_dir, exist_ok=True)
    os.makedirs(results_dir, exist_ok=True)

    slate_count = 0
    result_count = 0

    for date in sorted(by_date.keys()):
        picks = by_date[date]

        # Write slate
        slate_md = generate_slate(date, picks)
        with open(os.path.join(pred_dir, f"{date}.md"), "w") as f:
            f.write(slate_md)
        slate_count += 1

        # Write results (only if graded)
        results_md = generate_results(date, picks)
        if results_md:
            with open(os.path.join(results_dir, f"{date}.md"), "w") as f:
                f.write(results_md)
            result_count += 1

    print(f"Generated {slate_count} slate notes in {pred_dir}/")
    print(f"Generated {result_count} result notes in {results_dir}/")
    print(f"Open {args.output_dir} as an Obsidian vault (or symlink into your vault)")


if __name__ == "__main__":
    main()
