#!/usr/bin/env python3
"""Seeded synthetic benchmark for dependency discovery under bounded evidence budgets.

Policies see candidate dependency classes and probe descriptions, never hidden truth
or probe outcomes. The evaluator owns hidden worlds and simulates evidence.
"""
from __future__ import annotations
import argparse
import json
import random
import statistics
from dataclasses import dataclass
from typing import Callable

CATEGORIES = ("runtime_plugin", "shared_infrastructure", "external_contract",
              "parser_blindness", "temporal_coupling", "human_procedure")
FAMILIES = ("static", "runtime", "independent", "boundary")

@dataclass(frozen=True)
class Probe:
    id: str
    cost: int
    covers: tuple[str, ...]
    family: str

@dataclass(frozen=True)
class Scenario:
    """Public information supplied to policies. Contains no hidden category or outcomes."""
    id: str
    candidate_categories: tuple[str, ...]
    probes: tuple[Probe, ...]

@dataclass(frozen=True)
class HiddenWorld:
    category: str
    outcomes: dict[str, bool]
    unobservable: bool

def generate(seed: int, cases: int) -> tuple[list[Scenario], dict[str, HiddenWorld]]:
    rng = random.Random(seed)
    scenarios, worlds = [], {}
    for i in range(cases):
        # Candidate set and probe menu vary by case; the actual cause is evaluator-only.
        candidates = tuple(sorted(rng.sample(CATEGORIES, k=rng.randint(3, len(CATEGORIES)))))
        hidden = rng.choice(candidates)
        probes = []
        for j in range(rng.randint(5, 9)):
            family = rng.choice(FAMILIES)
            covered = tuple(sorted(rng.sample(candidates, k=rng.randint(1, min(3, len(candidates))))))
            probes.append(Probe(f"p{j}", rng.randint(1, 4), covered, family))
        # D5-style negative controls have no discriminating probe. Other cases
        # are guaranteed at least one probe whose declared coverage includes truth.
        unavailable = (i % 7 == 6)
        if not unavailable and not any(hidden in p.covers for p in probes):
            probes.append(Probe(f"p{len(probes)}", 2, (hidden,), "independent"))
        outcomes = {}
        for probe in probes:
            if unavailable:
                outcomes[probe.id] = False
            else:
                hit = hidden in probe.covers
                # Imperfect tests: 82% sensitivity and 8% false-positive rate.
                outcomes[probe.id] = (rng.random() < (0.82 if hit else 0.08))
        scenario_id = f"case-{rng.getrandbits(32):08x}"
        scenarios.append(Scenario(scenario_id, candidates, tuple(probes)))
        worlds[scenario_id] = HiddenWorld(hidden, outcomes, unavailable)
    return scenarios, worlds

Policy = Callable[[Scenario, int], list[str]]

def static_graph(s: Scenario, budget: int) -> list[str]:
    return []

def fixed_breadth_review(s: Scenario, budget: int) -> list[str]:
    """Choose cheapest probes first, irrespective of their coverage."""
    chosen, spent = [], 0
    for p in sorted(s.probes, key=lambda p: (p.cost, p.id)):
        if spent + p.cost <= budget:
            chosen.append(p.id)
            spent += p.cost
    return chosen

def greedy_coverage_review(s: Scenario, budget: int) -> list[str]:
    """Greedily maximize newly covered candidate classes per unit cost."""
    remaining = list(s.probes)
    uncovered = set(s.candidate_categories)
    chosen, spent = [], 0
    while remaining:
        affordable = [p for p in remaining if spent + p.cost <= budget]
        if not affordable:
            break
        p = max(affordable, key=lambda p: (len(uncovered.intersection(p.covers)) / p.cost,
                                          -p.cost, p.id))
        chosen.append(p.id)
        spent += p.cost
        uncovered.difference_update(p.covers)
        remaining.remove(p)
    return chosen

def diverse_review(s: Scenario, budget: int) -> list[str]:
    """Prefer probes from distinct method families, then fill remaining budget cheaply."""
    chosen, spent, families = [], 0, set()
    ordered = sorted(s.probes, key=lambda p: (p.family in families, p.cost, p.id))
    for p in ordered:
        if p.family not in families and spent + p.cost <= budget:
            chosen.append(p.id)
            spent += p.cost
            families.add(p.family)
    for p in sorted(s.probes, key=lambda p: (p.cost, p.id)):
        if p.id not in chosen and spent + p.cost <= budget:
            chosen.append(p.id)
            spent += p.cost
    return chosen

POLICIES = (static_graph, fixed_breadth_review, greedy_coverage_review, diverse_review)

def evaluate(policy: Policy, scenarios: list[Scenario], worlds: dict[str, HiddenWorld],
             budget: int) -> dict:
    rows = []
    for scenario in scenarios:
        selected = policy(scenario, budget)
        probe_by_id = {p.id: p for p in scenario.probes}
        if len(selected) != len(set(selected)) or any(a not in probe_by_id for a in selected):
            raise ValueError(f"{policy.__name__} selected invalid or duplicate probes")
        cost = sum(probe_by_id[a].cost for a in selected)
        if cost > budget:
            raise ValueError(f"{policy.__name__} exceeded budget")
        world = worlds[scenario.id]
        positives = [a for a in selected if world.outcomes[a]]
        # A positive probe only identifies a cause if its declared coverage contains it.
        correct = [a for a in positives if world.category in probe_by_id[a].covers]
        false = [a for a in positives if world.category not in probe_by_id[a].covers]
        found = bool(correct)
        abstained = not positives
        rows.append({"scenario": scenario.id, "selected": selected, "cost": cost,
                     "positive_probes": positives, "found": found,
                     "false_positive_probes": false, "abstained": abstained,
                     "correct_abstention": world.unobservable and abstained})
    n = len(rows)
    discoverable = sum(not worlds[s.id].unobservable for s in scenarios)
    found = sum(r["found"] for r in rows if not worlds[r["scenario"]].unobservable)
    return {"policy": policy.__name__, "seed": None, "budget_per_case": budget,
            "cases": n, "discoverable_cases": discoverable, "found": found,
            "recall_on_discoverable_cases": round(found / discoverable, 4) if discoverable else None,
            "correct_abstentions": sum(r["correct_abstention"] for r in rows),
            "false_positive_probes": sum(len(r["false_positive_probes"]) for r in rows),
            "total_cost": sum(r["cost"] for r in rows), "case_results": rows}

def run(seed: int, cases: int, budget: int) -> list[dict]:
    scenarios, worlds = generate(seed, cases)
    results = [evaluate(policy, scenarios, worlds, budget) for policy in POLICIES]
    for result in results:
        result["seed"] = seed
    return results

def summarize(runs: list[list[dict]]) -> list[dict]:
    summaries = []
    for policy in POLICIES:
        rows = [next(r for r in run_result if r["policy"] == policy.__name__) for run_result in runs]
        recalls = [r["recall_on_discoverable_cases"] for r in rows if r["recall_on_discoverable_cases"] is not None]
        total_cases = sum(r["cases"] for r in rows)
        summaries.append({
            "policy": policy.__name__,
            "runs": len(rows),
            "mean_recall": round(statistics.mean(recalls), 4) if recalls else None,
            "recall_sd": round(statistics.pstdev(recalls), 4) if len(recalls) > 1 else 0.0,
            "mean_false_positive_probes_per_case": round(sum(r["false_positive_probes"] for r in rows) / total_cases, 4),
            "mean_cost_per_case": round(sum(r["total_cost"] for r in rows) / total_cases, 4),
            "mean_correct_abstentions_per_run": round(statistics.mean(r["correct_abstentions"] for r in rows), 2),
        })
    return summaries

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20261220)
    parser.add_argument("--cases", type=int, default=70)
    parser.add_argument("--budget", type=int, default=8)
    parser.add_argument("--repeats", type=int, default=1, help="number of consecutive seeds to evaluate")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.cases < 7 or args.budget < 0 or args.repeats < 1:
        parser.error("--cases must be >= 7, --budget non-negative, and --repeats >= 1")
    runs = [run(args.seed + offset, args.cases, args.budget) for offset in range(args.repeats)]
    summaries = summarize(runs)
    if args.json:
        print(json.dumps({"summary": summaries, "runs": runs}, indent=2))
        return
    print(f"Seeded dependency benchmark | seeds={args.seed}..{args.seed + args.repeats - 1} "
          f"cases/seed={args.cases} budget/case={args.budget}")
    print(f"{'policy':<25} {'mean recall':>12} {'recall sd':>10} {'false+/case':>12} "
          f"{'cost/case':>10} {'abstain/run':>12}")
    for r in summaries:
        print(f"{r['policy']:<25} {r['mean_recall']:>12.3f} {r['recall_sd']:>10.3f} "
              f"{r['mean_false_positive_probes_per_case']:>12.3f} "
              f"{r['mean_cost_per_case']:>10.3f} {r['mean_correct_abstentions_per_run']:>12.2f}")

if __name__ == "__main__":
    main()
