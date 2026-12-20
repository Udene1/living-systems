import unittest
import benchmark

class BenchmarkTests(unittest.TestCase):
    def test_policy_input_does_not_expose_ground_truth(self):
        for scenario in benchmark.SCENARIOS:
            self.assertFalse(hasattr(scenario, 'hidden_dependency'))
            self.assertFalse(hasattr(scenario, 'evidence'))

    def test_no_policy_discovers_unobservable_dependency(self):
        for policy in benchmark.POLICIES:
            result = benchmark.evaluate(policy, 10)
            d5 = next(c for c in result["cases"] if c["scenario"] == "D5_no_distinguishing_evidence")
            self.assertFalse(d5["dependency_found"])
            self.assertTrue(d5["correct_abstention"])

    def test_adaptive_policy_finds_all_discoverable_cases_with_budget(self):
        result = benchmark.evaluate(benchmark.adaptive_evidence_policy, 5)
        self.assertEqual(result["found"], 4)

    def test_static_graph_does_not_claim_hidden_discoveries(self):
        result = benchmark.evaluate(benchmark.static_graph, 10)
        self.assertEqual(result["found"], 0)
        self.assertEqual(result["false_discoveries"], 0)

    def test_budget_is_respected(self):
        for policy in benchmark.POLICIES:
            result = benchmark.evaluate(policy, 2)
            self.assertTrue(all(c["cost"] <= 2 for c in result["cases"]))

if __name__ == "__main__":
    unittest.main()
