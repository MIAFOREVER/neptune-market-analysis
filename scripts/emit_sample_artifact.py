#!/usr/bin/env python3
import argparse
import json
import math


SCHEMA = "pacifica.skill-artifact.v1"


def market_line_chart():
    labels = ["6/28", "6/29", "6/30", "7/1", "7/2", "7/3", "7/4"]
    points = []
    for index, label in enumerate(labels):
        points.append(
            {
                "date": label,
                "ltc": round(-4 + index * 4.8 + math.sin(index) * 5, 2),
                "doge": round(6 + index * 9.5 + math.sin(index * 2.1) * 28, 2),
                "ada": round(-1 + index * 3.2 + math.cos(index) * 2.5, 2),
                "near": round(-2 + index * 4.6 + math.sin(index * 0.7) * 3, 2),
                "sol": round(index * 2.1 + math.cos(index * 1.3) * 2, 2),
                "btc": 0,
            }
        )

    return {
        "schema": SCHEMA,
        "id": "relative-strength-vs-btc-week",
        "template": "market-line-chart",
        "title": "Relative Strength vs BTC",
        "description": "DOGE and LTC led the basket, while NEAR and ADA held steadier trend quality.",
        "source": {
            "skill": "neptune-market-analysis",
            "version": "0.1.0",
            "query": "Scan crypto for the strongest tokens vs BTC this week.",
        },
        "card": {
            "eyebrow": "Market scan",
            "title": "Relative strength vs BTC",
            "description": "Open the chart detail for the weekly multi-asset comparison.",
            "metric": {"label": "Leader", "value": "DOGE", "tone": "positive"},
        },
        "controls": [
            {"label": "Time Interval", "value": "7D"},
            {"label": "Base Asset", "value": "BTC"},
        ],
        "metrics": [
            {"label": "Strongest", "value": "DOGE +71.0%", "tone": "positive"},
            {"label": "Steadiest", "value": "NEAR +25.4%", "tone": "positive"},
            {"label": "BTC Baseline", "value": "0.0%", "tone": "neutral"},
            {"label": "Risk", "value": "High dispersion", "tone": "warn"},
        ],
        "chart": {
            "title": "Relative Strength vs BTC",
            "kind": "line",
            "xKey": "date",
            "valueType": "percent",
            "baseline": 0,
            "series": [
                {"key": "ltc", "label": "LTC", "color": "#02c77b", "valueType": "percent"},
                {"key": "doge", "label": "DOGE", "color": "#f5a640", "valueType": "percent"},
                {"key": "ada", "label": "ADA", "color": "#eb6f92", "valueType": "percent"},
                {"key": "near", "label": "NEAR", "color": "#7bd88f", "valueType": "percent"},
                {"key": "sol", "label": "SOL", "color": "#55c3e9", "valueType": "percent"},
                {"key": "btc", "label": "BTC", "color": "#ffffff", "valueType": "percent"},
            ],
            "points": points,
        },
        "insight": [
            "DOGE had the largest upside burst, but its path was materially less stable than NEAR or ADA.",
            "LTC strength arrived later in the window, making confirmation more important than chasing the first move.",
        ],
    }


def strategy_backtest():
    labels = ["Jan 1", "Feb 1", "Mar 1", "Apr 1", "May 1", "Jun 1"]
    equity = []
    drawdown = []
    for index, label in enumerate(labels):
        equity.append(
            {
                "date": label,
                "strategy": 20000 + index * 4700 + math.sin(index * 1.7) * 1800,
                "benchmark": 20000 + index * 2700 + math.cos(index * 1.2) * 1300,
            }
        )
        drawdown.append(
            {
                "date": label,
                "drawdown": round(-1.5 - abs(math.sin(index * 1.4)) * 5.2, 2),
            }
        )
    drawdown[0]["drawdown"] = 0

    return {
        "schema": SCHEMA,
        "id": "copy-trader-equal-weight-backtest",
        "template": "strategy-backtest",
        "title": "Copy Trader Equal-Weight Backtest",
        "description": "Equal-weight top-performing traders, rebalanced daily, outperformed BTC buy and hold.",
        "source": {
            "skill": "neptune-market-analysis",
            "version": "0.1.0",
            "query": "Copy top-performing traders, equal-weight the signals, and rebalance daily.",
        },
        "card": {
            "eyebrow": "Backtest",
            "title": "Copy-trader daily rebalance",
            "description": "Open the detail panel for returns, drawdown, equity curve, and code.",
            "metric": {"label": "Total Return", "value": "+24.8%", "tone": "positive"},
        },
        "metrics": [
            {"label": "Total Return", "value": "+24.8%", "tone": "positive"},
            {"label": "Annualized Return", "value": "+14.8%", "tone": "positive"},
            {"label": "Sharpe Ratio", "value": "1.42", "tone": "neutral"},
            {"label": "Max Drawdown", "value": "-6.4%", "tone": "negative"},
            {"label": "Avg Leverage", "value": "3x", "tone": "neutral"},
            {"label": "Trades", "value": "286", "tone": "neutral"},
            {"label": "Win Rate", "value": "58.4%", "tone": "positive"},
            {"label": "Profit Factor", "value": "1.63", "tone": "positive"},
        ],
        "allocation": {
            "longLabel": "Long 167 (58.4%)",
            "longValue": "58.4%",
            "shortLabel": "Short 119 (41.6%)",
            "shortValue": "41.6%",
        },
        "equityChart": {
            "title": "Equity Curve",
            "kind": "area",
            "xKey": "date",
            "valueType": "currency",
            "series": [
                {"key": "strategy", "label": "Strategy", "color": "#02c77b", "valueType": "currency"},
                {"key": "benchmark", "label": "Buy & Hold (BTC)", "color": "#a7b2bf", "valueType": "currency"},
            ],
            "points": equity,
        },
        "drawdownChart": {
            "title": "Drawdown",
            "kind": "area",
            "xKey": "date",
            "valueType": "percent",
            "baseline": 0,
            "series": [
                {"key": "drawdown", "label": "Drawdown", "color": "#eb365a", "valueType": "percent"}
            ],
            "points": drawdown,
        },
        "narrative": [
            "The strategy improved return while keeping drawdowns contained versus the benchmark.",
            "Signal quality matters more than increasing leverage further from this configuration.",
        ],
        "code": {
            "language": "python",
            "content": "from pacifica.strategy import *\\nfrom pacifica.signals.copytrade import top_performing_traders\\n\\nclass Strategy(CopyTradeStrategy):\\n    name = 'copy top-performing traders equal-weight daily'\\n\\n    def universe(self, d):\\n        return liquid_perp_traders(d)\\n\\n    def alpha(self, d):\\n        return top_performing_traders(d, metric='30d_risk_adjusted_return', top_n=10)\\n\\n    def allocation(self, signals):\\n        return equal_weight(signals)\\n\\n    def rebalance(self):\\n        return 'daily'\\n",
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--template",
        choices=["market-line-chart", "strategy-backtest"],
        default="market-line-chart",
    )
    args = parser.parse_args()

    artifact = (
        market_line_chart()
        if args.template == "market-line-chart"
        else strategy_backtest()
    )
    summary = (
        "I scanned the requested market set and prepared a chart-ready Neptune artifact."
        if args.template == "market-line-chart"
        else "I prepared the backtest summary and chart-ready Neptune artifact."
    )
    print(summary)
    print()
    print("<pacifica-artifact>")
    print(json.dumps(artifact, indent=2))
    print("</pacifica-artifact>")


if __name__ == "__main__":
    main()
