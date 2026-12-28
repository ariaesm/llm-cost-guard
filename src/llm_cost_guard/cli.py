"""CLI for comparing LLM costs and enforcing budget caps."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from llm_cost_guard.pricing import compare_models, estimate_cost, estimate_tokens


def main() -> None:
    parser = argparse.ArgumentParser(description="Estimate LLM token costs and enforce budgets.")
    parser.add_argument("--input-tokens", type=int, default=0, help="Prompt tokens per request")
    parser.add_argument("--output-tokens", type=int, default=500, help="Completion tokens per request")
    parser.add_argument("--prompt-file", type=str, help="Estimate input tokens from a text file")
    parser.add_argument("--requests", type=int, default=1000, help="Number of requests")
    parser.add_argument("--model", type=str, help="Evaluate a single model against --max-cost")
    parser.add_argument("--max-cost", type=float, help="Budget cap in USD (exits 1 if exceeded)")
    args = parser.parse_args()

    in_tokens = args.input_tokens
    if args.prompt_file:
        in_tokens = estimate_tokens(Path(args.prompt_file).read_text(encoding="utf-8"))

    if args.model:
        cost = estimate_cost(args.model, in_tokens, args.output_tokens, args.requests)
        print(f"{args.model}: ${cost:.4f} for {args.requests:,} requests ({in_tokens} in / {args.output_tokens} out)")
        if args.max_cost is not None and cost > args.max_cost:
            print(f"BUDGET EXCEEDED: ${cost:.4f} > ${args.max_cost:.4f}", file=sys.stderr)
            sys.exit(1)
        return

    rows = compare_models(in_tokens, args.output_tokens, args.requests)
    print(f"Comparison for {args.requests:,} requests ({in_tokens} in / {args.output_tokens} out tokens):")
    print(f"{'Model':<20} | {'Provider':<10} | {'Total Cost (USD)':>16}")
    print("-" * 52)
    for r in rows:
        print(f"{r['model']:<20} | {r['provider']:<10} | ${r['total_cost_usd']:>15.4f}")


if __name__ == "__main__":
    main()
