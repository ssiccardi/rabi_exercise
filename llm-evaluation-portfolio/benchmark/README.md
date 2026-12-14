# Benchmark

This directory defines the minimum viable adversarial benchmark.

Planned target:

- approximately 12 items;
- independent task IDs and versioned prompts;
- immutable input manifests and file hashes;
- isolated model-run instructions;
- randomized parameter and naming variants;
- public development cases and private holdout cases;
- falsifiable expected checks;
- explicit contamination controls.

The current catalog is `manifest.json`; the validated expanded form is `catalog.json`.
Task definitions are in `tasks/`, candidate-visible fixtures are in `fixtures/`, and
evaluator-only material is in `evaluator-only/`.

Start with [task-overview.md](task-overview.md) for the selection rationale, weights,
oracle types, and current limitations.

Build and validate the catalog from the portfolio root:

```text
python scripts/build_benchmark.py
```

Prepare an isolated candidate workspace:

```text
python scripts/prepare_task_workspace.py qem-001 C:\temp\run-qem-001
```

The preparation script emits only the prompt and candidate-visible fixtures. It does not
copy expected behaviors, oracle policy, prior model answers, Git history, or evaluator-only
material.

No benchmark result is considered valid until its task prompt, input files, model
configuration, execution logs, and output hashes are recorded.

