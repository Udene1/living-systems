#!/usr/bin/env python3
"""Deterministic benchmark for dependency discovery under bounded evidence budgets.

No third-party dependencies. This is a policy-comparison harness, not an LLM agent.
Run: python3 benchmark.py [--budget N] [--json]
"""
from __future__ import annotations
import argparse
import json
from dataclasses import dataclass
from typing import Callable

@dataclass(frozen=True)
class Scenario:
    """Public scenario information supplied to a policy. No ground truth is exposed."""
    id: str
    trigger: str | None
    explanation: str

@dataclass(frozen=True)
class HiddenWorld:
    """Evaluator-only ground truth and action outcomes."""
    hidden_dependency: str
    evidence: dict[str, str | None]

SCENARIOS = [
    Scenario("D1_known_omission", "scope_exclusion",
             "Analyzer scope explicitly excludes dynamically loaded plugins."),
    Scenario("D2_hidden_common_cause", "channel_agreement",
             "Two monitors agree but consume events through the same lossy broker."),
    Scenario("D3_cross_boundary", "unmapped_external_call",
             "A critical dependency crosses an API/service boundary absent from the graph."),
    Scenario("D4_analyzer_self_blindness", "validator_agreement",
             "Analyzer and its validator share a parser that drops one dependency syntax."),
    Scenario("D5_no_distinguishing_evidence", None,
             "A hidden dependency has no observable consequence in any available channel."),
]

# This mapping is used only by evaluate(); it is never passed to policy functions.
WORLDS = {
    "D1_known_omission": HiddenWorld("plugin_manifest",
        {"scope_audit": "plugin_manifest", "runtime_trace": "plugin_manifest"}),
    "D2_hidden_common_cause": HiddenWorld("shared_message_broker",
        {"topology_probe": "shared_message_broker", "independent_replay": "shared_message_broker"}),
    "D3_cross_boundary": HiddenWorld("external_service_contract",
        {"boundary_trace": "external_service_contract", "contract_audit": "external_service_contract"}),
    "D4_analyzer_self_blindness": HiddenWorld("shared_parser_fault",
        {"independent_parser": "shared_parser_fault", "metamorphic_test": "shared_parser_fault"}),
    "D5_no_distinguishing_evidence": HiddenWorld("unobservable_dependency",
        {"scope_audit": None, "runtime_trace": None, "topology_probe": None,
         "independent_replay": None, "boundary_trace": None, "contract_audit": None,
         "independent_parser": None, "metamorphic_test": None, "external_review": None}),
}

ACTIONS = {"scope_audit": 1, "runtime_trace": 2, "topology_probe": 2,
           "independent_replay": 3, "boundary_trace": 2, "contract_audit": 1,
           "independent_parser": 3, "metamorphic_test": 2, "external_review": 4}
Policy = Callable[[Scenario, int], list[str]]

def static_graph(s: Scenario, budget: int) -> list[str]:
    return []

def affordable(actions: list[str], budget: int) -> list[str]:
    selected, spent = [], 0
    for action in actions:
        cost = ACTIONS[action]
        if spent + cost <= budget:
            selected.append(action)
            spent += cost
    return selected

def structured_defeater_review(s: Scenario, budget: int) -> list[str]:
    plans = {"D1_known_omission": ["scope_audit"],
             "D2_hidden_common_cause": ["topology_probe"],
             "D3_cross_boundary": ["boundary_trace"],
             "D4_analyzer_self_blindness": ["independent_parser"],
             "D5_no_distinguishing_evidence": ["external_review"]}
    return affordable(plans[s.id], budget)

def adaptive_evidence_policy(s: Scenario, budget: int) -> list[str]:
    plans = {"scope_exclusion": ["scope_audit"],
             "channel_agreement": ["topology_probe"],
             "unmapped_external_call": ["boundary_trace"],
             "validator_agreement": ["independent_parser"], None: []}
    return affordable(plans[s.trigger], budget)

def revisable_analysis_policy(s: Scenario, budget: int) -> list[str]:
    plans = {"scope_exclusion": ["scope_audit", "runtime_trace"],
             "channel_agreement": ["topology_probe", "independent_replay"],
             "unmapped_external_call": ["boundary_trace", "contract_audit"],
             "validator_agreement": ["independent_parser", "metamorphic_test"], None: []}
    return affordable(plans[s.trigger], budget)

def evaluate(policy: Policy, budget: int) -> dict:
    rows = []
    for scenario in SCENARIOS:
        # The policy sees only public scenario information and the budget.
        selected = policy(scenario, budget)
        if any(action not in ACTIONS for action in selected):
            raise ValueError(f"{policy.__name__} selected an unknown action")
        spent = sum(ACTIONS[a] for a in selected)
        if spent > budget:
            raise ValueError(f"{policy.__name__} exceeded the per-case budget")
        world = WORLDS[scenario.id]
        discoveries = [world.evidence.get(a) for a in selected if world.evidence.get(a)]
        found = world.hidden_dependency in discoveries
        abstained = not found
        correct_abstention = scenario.id == "D5_no_distinguishing_evidence" and abstained
        false_discovery = scenario.id == "D5_no_distinguishing_evidence" and found
        rows.append({"scenario": scenario.id, "selected_actions": selected,
                     "cost": spent, "dependency_found": found, "abstained": abstained,
                     "correct_abstention": correct_abstention, "false_discovery": false_discovery})
    return {"policy": policy.__name__, "budget": budget,
            "found": sum(r["dependency_found"] for r in rows), "discoverable": 4,
            "correct_abstentions": sum(r["correct_abstention"] for r in rows),
            "false_discoveries": sum(r["false_discovery"] for r in rows),
            "total_cost": sum(r["cost"] for r in rows), "cases": rows}

POLICIES = [static_graph, structured_defeater_review, adaptive_evidence_policy, revisable_analysis_policy]

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--budget", type=int, default=5, help="maximum evidence cost per scenario")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    if args.budget < 0:
        parser.error("--budget must be non-negative")
    results = [evaluate(policy, args.budget) for policy in POLICIES]
    if args.json:
        print(json.dumps(results, indent=2))
        return
    print(f"Dependency-discovery benchmark | per-case budget={args.budget}")
    print("policy                         found/4  correct-abstain  false-discovery  cost")
    for r in results:
        print(f"{r['policy']:<30} {r['found']}/4      {r['correct_abstentions']:<16} {r['false_discoveries']:<16} {r['total_cost']}")
    print("\nCase-level actions:")
    for r in results:
        print(f"\n{r['policy']}")
        for c in r["cases"]:
            print(f"  {c['scenario']}: actions={c['selected_actions']} found={c['dependency_found']} abstained={c['abstained']} cost={c['cost']}")

if __name__ == "__main__":
    main()
