import unittest
import benchmark

class BenchmarkTests(unittest.TestCase):
    def test_policy_inputs_do_not_expose_hidden_world_or_control_label(self):
        scenarios, worlds = benchmark.generate(123, 14)
        for scenario in scenarios:
            self.assertFalse(hasattr(scenario, "hidden_category"))
            self.assertFalse(hasattr(scenario, "outcomes"))
            self.assertFalse(hasattr(scenario, "unobservable"))
            self.assertFalse(hasattr(scenario, "evidence_unavailable"))
        self.assertTrue(all(hasattr(world, "unobservable") for world in worlds.values()))

    def test_each_discoverable_case_has_a_discriminating_probe(self):
        scenarios, worlds = benchmark.generate(2026, 70)
        for scenario in scenarios:
            if not worlds[scenario.id].unobservable:
                self.assertTrue(any(worlds[scenario.id].category in p.covers for p in scenario.probes))

    def test_generation_is_reproducible_for_same_seed(self):
        a, aw = benchmark.generate(99, 21)
        b, bw = benchmark.generate(99, 21)
        self.assertEqual(a, b)
        self.assertEqual(aw, bw)

    def test_different_seeds_change_generated_worlds(self):
        a, aw = benchmark.generate(1, 21)
        b, bw = benchmark.generate(2, 21)
        self.assertNotEqual((a, aw), (b, bw))

    def test_all_policies_respect_budget(self):
        scenarios, worlds = benchmark.generate(2026, 70)
        for policy in benchmark.POLICIES:
            result = benchmark.evaluate(policy, scenarios, worlds, 5)
            self.assertTrue(all(case["cost"] <= 5 for case in result["case_results"]))

    def test_unobservable_controls_never_produce_true_positive(self):
        scenarios, worlds = benchmark.generate(20261220, 70)
        for policy in benchmark.POLICIES:
            result = benchmark.evaluate(policy, scenarios, worlds, 20)
            for case in result["case_results"]:
                if worlds[case["scenario"]].unobservable:
                    self.assertFalse(case["found"])
                    self.assertTrue(case["correct_abstention"])
                    self.assertEqual(case["positive_probes"], [])

    def test_greedy_and_diverse_policies_select_only_available_probes(self):
        scenarios, worlds = benchmark.generate(7, 14)
        for scenario in scenarios:
            valid = {p.id for p in scenario.probes}
            for policy in (benchmark.greedy_coverage_review, benchmark.diverse_review):
                selected = policy(scenario, 8)
                self.assertEqual(len(selected), len(set(selected)))
                self.assertTrue(set(selected).issubset(valid))

    def test_repeated_seed_summary_is_reproducible(self):
        runs_a = [benchmark.run(40 + i, 70, 8) for i in range(3)]
        runs_b = [benchmark.run(40 + i, 70, 8) for i in range(3)]
        self.assertEqual(benchmark.summarize(runs_a), benchmark.summarize(runs_b))
        self.assertEqual(len(benchmark.summarize(runs_a)), len(benchmark.POLICIES))

    def test_results_report_discoverable_cases_separately(self):
        result = benchmark.run(20261220, 70, 8)
        for row in result:
            self.assertEqual(row["discoverable_cases"], 60)
            self.assertEqual(row["cases"], 70)
            self.assertGreaterEqual(row["found"], 0)
            self.assertLessEqual(row["found"], row["discoverable_cases"])

if __name__ == "__main__":
    unittest.main()
