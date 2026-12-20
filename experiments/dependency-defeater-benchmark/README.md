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
4. Revisable analysis policy, which can choose a second analysis method within the same budget.

All policies receive the same scenario description, trigger, action menu, and per-case budget. Hidden ground truth and evidence outcomes are only used by the evaluator. The policies are hand-coded baselines, **not** LLM agents; the benchmark isolates the experimental task before adding a model.

## Important limitations

This is a toy benchmark, not evidence of real-world performance or novelty. Triggers are supplied as observable scenario signals; the benchmark does not yet test whether a system can discover its own triggers. The four discoverable cases each have a deliberately available evidence action. D5 is an impossibility/abstention control: no policy can legitimately infer the hidden dependency from the supplied evidence. A policy that claims otherwise is wrong.

The current policy set is intentionally transparent and deterministic. Before interpreting results, inspect the scenario definitions and action outcomes. A later version should add randomized seeds, blinded scenario generation, partial/noisy evidence, adversarially correlated tools, and an independently authored policy implementation.

## Metrics

- Discoverable dependencies found (out of four).
- Correct abstention on D5.
- False discovery on D5.
- Evidence-action cost.
- Per-case actions and outcomes.

A higher discovery count alone is not success: it must be balanced against cost, false claims, and correct abstention.
