# Dependency & Defeater Benchmark (v0.1)

A small deterministic benchmark for comparing dependency-discovery policies under bounded evidence budgets. It is the first executable experiment for the Living Systems research project.

## Run

Requires Python 3.10+; standard library only.

```bash
python3 benchmark.py
python3 -m unittest -v
python3 benchmark.py --budget 2 --json
```

## What it tests

Five synthetic cases:

- **D1 known omission:** analyzer scope explicitly excludes a dependency class.
- **D2 hidden common cause:** apparently independent channels share infrastructure.
- **D3 cross-boundary dependency:** a relevant relation crosses an unmodelled service boundary.
- **D4 analyzer self-blindness:** analyzer and validator share a parser defect.
- **D5 no distinguishing evidence:** the hidden dependency has no observable consequence in any available channel.

Four policies:

1. Static graph only.
2. Structured defeater review with a fixed action plan.
3. Adaptive evidence selection using observable triggers.
4. Multi-method review, which can choose a second analysis method within the same budget.

All policies receive the same scenario description, trigger, action menu, and per-case budget. Hidden ground truth and evidence outcomes are only used by the evaluator. The policies are hand-coded baselines, **not** LLM agents; the benchmark isolates the experimental task before adding a model.

## Important limitations

This is a toy benchmark, not evidence of real-world performance or novelty. Triggers are supplied as observable scenario signals; the benchmark does not yet test whether a system can discover its own triggers. The four discoverable cases each have a deliberately available evidence action. D5 is an impossibility/abstention control: no policy can legitimately infer the hidden dependency from the supplied evidence. A policy that claims otherwise is wrong.

The current policy set is intentionally transparent and deterministic. Policies receive only the public scenario identifier, trigger, explanation, and budget; the evaluator alone holds hidden dependencies and action outcomes. A test asserts that hidden ground truth is absent from policy inputs. Before interpreting results, inspect the scenario definitions and action outcomes. A later version should add randomized seeds, blinded scenario generation, partial/noisy evidence, adversarially correlated tools, and an independently authored policy implementation.

## Metrics

- Discoverable dependencies found (out of four).
- Correct abstention on D5.
- False discovery on D5.
- Evidence-action cost.
- Per-case actions and outcomes.

A higher discovery count alone is not success: it must be balanced against cost, false claims, and correct abstention.


## Fixture run (budget 5)

The deterministic fixture currently produces:

| Policy | Discoverable dependencies found | Correct D5 abstention | Evidence cost |
|---|---:|---:|---:|
| Static graph | 0/4 | 1 | 0 |
| Structured defeater review | 4/4 | 1 | 12 |
| Adaptive evidence selection | 4/4 | 1 | 8 |
| Multi-method review | 4/4 | 1 | 16 |

These are sanity-check outputs from hand-authored scenario/action mappings, **not empirical evidence** that adaptive selection generally outperforms structured review. The action menu was constructed so each observable trigger has a matching discriminating action. The result only confirms that the harness accounts for discovery, cost, and abstention, and that adding a second method has no demonstrated benefit in these cases.

The next version must use independently authored or randomized hidden dependency structures, partially informative evidence, correlated tools, and a policy that does not receive scenario labels. Only then can we test generalization rather than recognition of the fixture.
