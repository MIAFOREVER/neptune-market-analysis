---
name: neptune-market-analysis
description: Generate crypto market analysis, relative-strength scans, BTC comparison charts, and strategy backtest summaries that Neptune can render as structured Pacifica chart artifacts. Use when the user asks for chart-ready market research, strongest tokens versus BTC, multi-asset performance scans, copy-trading/backtest reports, or data formatted for Pacifica/Neptune detail panels.
---

# Neptune Market Analysis

## Overview

Produce concise trading research plus a machine-readable Neptune artifact block that Pacifica can render as a chat card and expandable detail panel.

## Workflow

1. Clarify the universe, base asset, interval, and time range only when missing and risky. Otherwise infer conservative defaults from the user request.
2. Gather or use the available market/backtest data. If live data is unavailable, state the assumption in the visible prose.
3. Write a short human summary first.
4. Append exactly one `<pacifica-artifact>...</pacifica-artifact>` block containing valid JSON.
5. Do not wrap the artifact JSON in Markdown fences.

## Artifact Format

Read `references/artifact-schema.md` before emitting an artifact. The frontend currently supports:

- `market-line-chart` for relative strength, price, funding, or multi-asset line/area charts.
- `strategy-backtest` for copy-trading or strategy reports with metrics, equity, drawdown, and optional code.

Use `"schema": "pacifica.skill-artifact.v1"`. Percent chart values are whole percentages, so `12.5` means `12.5%`.

## Sample Output

Run `scripts/emit_sample_artifact.py --template market-line-chart` for a deterministic example of the exact envelope and JSON shape. Use it as a structural reference, not as live market data.
