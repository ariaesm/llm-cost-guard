"""Token estimation and model pricing comparison (USD per 1M tokens)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List

PERSO_ARABIC_RE = re.compile(r"[\u0600-\u06FF]")


@dataclass(frozen=True)
class ModelPricing:
    model: str
    provider: str
    input_per_1m: float
    output_per_1m: float


# Illustrative baseline USD per 1M tokens
PRICING_TABLE: Dict[str, ModelPricing] = {
    "gpt-4o": ModelPricing("gpt-4o", "OpenAI", 2.50, 10.00),
    "gpt-4o-mini": ModelPricing("gpt-4o-mini", "OpenAI", 0.15, 0.60),
    "claude-sonnet-4": ModelPricing("claude-sonnet-4", "Anthropic", 3.00, 15.00),
    "claude-haiku-3.5": ModelPricing("claude-haiku-3.5", "Anthropic", 0.80, 4.00),
    "gemini-2.5-pro": ModelPricing("gemini-2.5-pro", "Google", 1.25, 10.00),
    "gemini-2.5-flash": ModelPricing("gemini-2.5-flash", "Google", 0.15, 0.60),
}


def estimate_tokens(text: str) -> int:
    """Estimate tokens with script-aware weighting for Latin vs. Perso-Arabic text."""
    if not text:
        return 0
    fa_chars = len(PERSO_ARABIC_RE.findall(text))
    other_chars = len(text) - fa_chars
    return max(1, int(round((other_chars / 4.0) + (fa_chars / 1.8))))


def estimate_cost(
    model: str,
    input_tokens: int,
    output_tokens: int,
    requests: int = 1,
) -> float:
    """Calculate total USD cost for the given token counts and request volume."""
    if model not in PRICING_TABLE:
        raise KeyError(f"Unknown model: {model}")
    if input_tokens < 0 or output_tokens < 0 or requests < 0:
        raise ValueError("Token counts and requests must be non-negative")
    p = PRICING_TABLE[model]
    single = (input_tokens / 1_000_000) * p.input_per_1m + (output_tokens / 1_000_000) * p.output_per_1m
    return round(single * requests, 6)


def compare_models(
    input_tokens: int,
    output_tokens: int,
    requests: int = 1000,
) -> List[Dict[str, object]]:
    """Return all models sorted from cheapest to most expensive."""
    rows: List[Dict[str, object]] = []
    for name, pricing in PRICING_TABLE.items():
        cost = estimate_cost(name, input_tokens, output_tokens, requests=requests)
        rows.append(
            {
                "model": name,
                "provider": pricing.provider,
                "input_per_1m": pricing.input_per_1m,
                "output_per_1m": pricing.output_per_1m,
                "total_cost_usd": cost,
            }
        )
    rows.sort(key=lambda r: float(r["total_cost_usd"]))
    return rows
