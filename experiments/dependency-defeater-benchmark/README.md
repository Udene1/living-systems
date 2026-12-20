# Dependency & Defeater Benchmark (v0.2)

A seeded synthetic benchmark for comparing dependency-discovery policies under bounded evidence budgets. Standard library only; no network or third-party packages.

## Run

Requires Python 3.10+.

```bash
python3 benchmark.py
python3 -m unittest -v
python3 benchmark.py --seed 42 --cases 140 --budget 8 --repeats 20
python3 benchmark.py --seed 42 --cases 140 --budget 8 --repeats 20 --json
```

Arguments:
- `--seed`: deterministic world-generation seed (default `20261220`).
- `--cases`: number of generated cases; must be at least 7 (default `70`).
- `--budget`: maximum evidence cost per case (default `8`).
- `--repeats`: number of consecutive seeds to evaluate and aggregate (default `1`).
- `--json`: emit aggregate summaries and per-seed, per-case results.

## Design

Each generated case has:
- a public set of candidate dependency classes;
- a public menu of probes, each with cost, declared coverage, and method family;
- an evaluator-only hidden dependency class;
- evaluator-only probe outcomes.

The hidden cause is selected from the candidate classes. Probe outcomes are imperfect: when a probe covers the hidden cause, it returns positive with 82% probability; otherwise it has an 8% false-positive probability. A negative-control case is generated every seventh case. In that case no probe can distinguish the hidden cause and every probe returns negative.

Policies receive the public candidate classes and probe menu, but not the hidden cause, probe outcomes, or negative-control label.

## Policies compared

1. **Static graph:** takes no additional evidence actions.
2. **Fixed breadth review:** chooses the cheapest probes first.
3. **Greedy coverage review:** chooses probes that cover the largest number of as-yet-uncovered candidate classes per unit cost.
4. **Diverse review:** first selects affordable probes from distinct method families, then fills remaining budget with the cheapest probes.

These are transparent heuristic baselines, not LLM agents. The greedy and diverse policies can inspect the declared probe coverage. They do not get to inspect whether a probe will succeed.

## Metrics

- **Recall on discoverable cases:** cases with at least one true-positive probe, divided by cases where evidence was available.
- **Correct abstentions:** negative controls where the policy received no positive probe and did not claim a discovery.
- **False-positive probes:** positive probe results whose declared coverage did not include the hidden cause.
- **Evidence cost:** total cost across cases.

A positive probe is not automatically a correct discovery. The evaluator checks whether its declared coverage contains the hidden cause. False-positive evidence is counted separately. The benchmark currently does not model calibrated posterior probabilities or multi-probe claim fusion.

## Limitations

This remains a synthetic benchmark, not evidence of real-world performance or novelty. Probe coverage is visible and assumed accurate; real analyzers may have incorrect coverage descriptions. The generated candidate categories are a closed hypothesis space, so the benchmark does not test invention of a genuinely new dependency category. The negative control tests whether policies abstain when all available evidence is negative; it does not prove that a real system can recognize every case of non-identifiability.

The benchmark also does not yet model sequential adaptation: policies choose their full probe set before seeing any outcomes. A next version could let policies choose each subsequent probe based on earlier results, while keeping the same action budget and withholding hidden truth.

## Interpretation

Do not compare policies using recall alone. A strategy that runs many probes can improve recall while also increasing false positives and cost. The meaningful comparison is the trade-off among discovery, false positives, abstention, and evidence expenditure.

A reproducible run is identified by its starting seed, repeat count, case count, and budget. The summary reports mean recall, population standard deviation across seeds, mean false-positive probes per case, mean cost per case, and mean correct abstentions per run. These are descriptive summaries, not confidence intervals. For claims about policy performance, use many seeds and report uncertainty with an appropriate statistical analysis.


## Initial ten-seed result

GitHub Actions run: https://github.com/Udene1/living-systems/actions/runs/50683310802

Configuration: seeds 20261220–20261229; 70 cases per seed; 5 evidence-cost units per case; 10 negative controls per seed.

| Policy | Mean recall | Recall SD | False-positive probes / case | Mean cost / case |
|---|---:|---:|---:|---:|
| Static graph | 0.000 | 0.000 | 0.000 | 0.000 |
| Fixed breadth review | 0.737 | 0.046 | 0.114 | 4.300 |
| Greedy coverage review | 0.828 | 0.032 | 0.100 | 4.477 |
| Diverse review | 0.735 | 0.060 | 0.109 | 4.450 |

All policies correctly abstained on all 10 negative controls per seed.

### Interpretation

In this generated environment, greedy coverage review found more discoverable dependencies than fixed breadth review and diverse review. It also spent slightly more evidence budget than either. Its false-positive probe rate was slightly lower in this run. This is a preliminary result about these specific synthetic distributions and heuristics—not evidence that greedy evidence selection is generally superior.

The benchmark makes probe coverage visible and trustworthy, which is a strong simplifying assumption. It also uses a closed set of six candidate dependency classes. A policy that invents an unlisted class cannot currently express that hypothesis. The current result therefore tests selection among known candidate categories, not autonomous discovery of a new dependency ontology.

CI completed successfully: eight unit tests passed, followed by the ten-seed benchmark. The run is reproducible from the recorded starting seed, case count, and budget.
