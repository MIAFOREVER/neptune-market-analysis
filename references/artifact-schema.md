# Pacifica Artifact Schema

Use this envelope after the visible answer:

```text
<pacifica-artifact>
{ ...valid JSON... }
</pacifica-artifact>
```

Do not place the JSON in a Markdown code fence. Emit one artifact unless the user explicitly asks for multiple panels.

## Common Fields

```json
{
  "schema": "pacifica.skill-artifact.v1",
  "id": "stable-kebab-case-id",
  "template": "market-line-chart",
  "title": "Relative Strength vs BTC",
  "description": "One sentence shown at the top of the detail panel.",
  "source": {
    "skill": "neptune-market-analysis",
    "version": "0.1.0",
    "query": "User request or concise data assumption."
  },
  "card": {
    "eyebrow": "Market scan",
    "title": "Alt strength vs BTC",
    "description": "Short card copy.",
    "metric": { "label": "Leader", "value": "DOGE", "tone": "positive" }
  }
}
```

Metric tones: `neutral`, `positive`, `negative`, `warn`.

Chart value types: `number`, `percent`, `currency`. Percent values are whole percentages, so `8.4` renders as `8.4%`.

## Template: market-line-chart

Use for relative strength, price movement, funding rates, or multi-asset comparisons.

Required fields:

```json
{
  "template": "market-line-chart",
  "controls": [
    { "label": "Time Interval", "value": "7D" },
    { "label": "Base Asset", "value": "BTC" }
  ],
  "metrics": [
    { "label": "Strongest", "value": "DOGE +71.0%", "tone": "positive" }
  ],
  "chart": {
    "title": "Relative Strength vs BTC",
    "kind": "line",
    "xKey": "date",
    "valueType": "percent",
    "baseline": 0,
    "series": [
      { "key": "ltc", "label": "LTC", "color": "#02c77b", "valueType": "percent" },
      { "key": "doge", "label": "DOGE", "color": "#f5a640", "valueType": "percent" }
    ],
    "points": [
      { "date": "6/28", "ltc": -2.1, "doge": 6.3 },
      { "date": "6/29", "ltc": 3.4, "doge": 12.2 }
    ]
  },
  "insight": [
    "DOGE led but volatility expanded.",
    "NEAR and ADA showed steadier continuation quality."
  ]
}
```

## Template: strategy-backtest

Use for strategy/copy-trade reports. Include code when the user asks for a code view or the strategy can be represented compactly.

Required fields:

```json
{
  "template": "strategy-backtest",
  "metrics": [
    { "label": "Total Return", "value": "+24.8%", "tone": "positive" },
    { "label": "Max Drawdown", "value": "-6.4%", "tone": "negative" }
  ],
  "allocation": {
    "longLabel": "Long 167 (58.4%)",
    "longValue": "58.4%",
    "shortLabel": "Short 119 (41.6%)",
    "shortValue": "41.6%"
  },
  "equityChart": {
    "title": "Equity Curve",
    "kind": "area",
    "xKey": "date",
    "valueType": "currency",
    "series": [
      { "key": "strategy", "label": "Strategy", "color": "#02c77b", "valueType": "currency" },
      { "key": "benchmark", "label": "Buy & Hold (BTC)", "color": "#a7b2bf", "valueType": "currency" }
    ],
    "points": [
      { "date": "Jan 1", "strategy": 20000, "benchmark": 20000 },
      { "date": "Feb 1", "strategy": 25600, "benchmark": 22200 }
    ]
  },
  "drawdownChart": {
    "title": "Drawdown",
    "kind": "area",
    "xKey": "date",
    "valueType": "percent",
    "baseline": 0,
    "series": [
      { "key": "drawdown", "label": "Drawdown", "color": "#eb365a", "valueType": "percent" }
    ],
    "points": [
      { "date": "Jan 1", "drawdown": 0 },
      { "date": "Feb 1", "drawdown": -4.2 }
    ]
  },
  "code": {
    "language": "python",
    "content": "from pacifica.strategy import *\\n..."
  }
}
```
