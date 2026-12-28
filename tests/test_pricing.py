import unittest

from llm_cost_guard.pricing import compare_models, estimate_cost, estimate_tokens


class TestLLMCostGuard(unittest.TestCase):
    def test_estimate_cost(self):
        cost = estimate_cost("gpt-4o-mini", input_tokens=1_000_000, output_tokens=1_000_000, requests=1)
        self.assertAlmostEqual(cost, 0.75, places=6)

    def test_compare_models_sorted(self):
        rows = compare_models(1000, 500, requests=1000)
        costs = [r["total_cost_usd"] for r in rows]
        self.assertEqual(costs, sorted(costs))

    def test_persian_tokens(self):
        en = estimate_tokens("Explain machine learning in short.")
        fa = estimate_tokens("یادگیری ماشین را کوتاه توضیح بده.")
        self.assertGreater(fa, en)


if __name__ == "__main__":
    unittest.main()
