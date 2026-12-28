# llm-cost-guard

[![CI](https://github.com/ariaesm/llm-cost-guard/actions/workflows/ci.yml/badge.svg)](https://github.com/ariaesm/llm-cost-guard/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](#)

A **zero-dependency FinOps CLI and library** to estimate LLM token costs (with script-aware weighting for English & Persian), compare providers side-by-side, and enforce hard budget caps in CI/CD.

## Usage

```bash
# Compare models for 10,000 requests
PYTHONPATH=src python3 -m llm_cost_guard.cli --input-tokens 1200 --output-tokens 400 --requests 10000

# Enforce a budget cap in CI
PYTHONPATH=src python3 -m llm_cost_guard.cli --model gpt-4o --prompt-file prompt.txt --output-tokens 500 --requests 1000 --max-cost 10.0
```

> Pricing values in `PRICING_TABLE` are baseline reference rates in USD per 1M tokens. Update them anytime for custom enterprise discounts.

## License

MIT © Aria Esmaeilzadeh
