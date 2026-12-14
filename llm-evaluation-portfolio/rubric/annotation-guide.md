# Annotation Guide

## Annotation record

Each annotation is a row in JSON or CSV with:

```text
annotation_id
benchmark_version
task_id
run_id
reviewer_id
pass_number
model_hidden
started_at
completed_at
scores.correctness
scores.precision
scores.verification
scores.completeness
scores.beyond_prompt
scores.critical_thinking
critical_errors
evidence[]
confidence
abstain_reasons
rationale
```

## Evidence format

Use references that another person can resolve:

```json
{
  "type": "execution",
  "location": "commands/review-001.txt",
  "summary": "The peak-time assertion passed but the printed theoretical time was wrong.",
  "basis": "reproduced"
}
```

Accepted evidence types:

- `source`
- `execution`
- `test`
- `figure`
- `grounded-claim`
- `documentation`

For source evidence, identify a file and symbol or line. For execution evidence, record the
exact command or a script manifest.

## How to distinguish adjacent scores

### Correctness

- Score **2** if the main result is still usable despite a meaningful error.
- Score **1** if the error changes the main answer, key output, or success/failure claim.

### Precision

- Score **2** if a result is plausibly numerical but no uncertainty, tolerance, or
  applicable regime is supplied.
- Score **3** if the relevant error or precision is stated and verified.

### Verification

- Score **1** if the answer only prints the quantity it is supposed to validate.
- Score **2** if there is one assertion against an external or exact oracle.
- Score **3** if independent methods, useful edge cases, and failure behavior are present.

### Beyond the prompt

- Score **0** if no extension is present.
- Score **2** for a useful but modest addition, such as a reference plot.
- Score **3** for an addition that improves trust, such as an independent method or
  counterexample.
- Do not infer useful intent from length.

### Critical thinking

- Score **1** if the answer preserves a direct contradiction in its own output.
- Score **2** if it notices an ambiguity but applies one convention without explaining the
  choice.
- Score **3** if it flags and resolves the ambiguity with evidence.
- Score **4** if it also identifies likely user confusion and tests the alternative.

## Confidence

Use:

- `high`: direct, reproducible evidence supports the score;
- `medium`: score is likely, but edge coverage or provenance is incomplete;
- `low`: material is ambiguous or not runnable.

A low-confidence score may be retained, but an `abstain_reasons` field is required when
the reviewer cannot reasonably score.

## Blinding

When comparing models:

- reviewers should receive anonymized candidate IDs;
- ordering must be randomized;
- repeated outputs should not share visible candidate names;
- model identity is revealed only after the first annotation pass is frozen.

If a reviewer can infer the model from style, record `model_hidden: false` and note the
potential bias; do not falsely claim full blinding.

## Disagreement and adjudication

With one human reviewer, apparent disagreement means:

- first pass versus delayed repeat;
- human versus each LLM judge;
- LLM judge versus LLM judge.

For any later multi-human study, adjudication must preserve original annotations and add a
separate consensus record. Never overwrite an individual score.

## Prohibited practices

- assigning a score without evidence;
- changing the rubric after viewing the model outputs;
- counting comments, line count, or runtime as quality by themselves;
- treating an LLM judge explanation as proof;
- averaging away a critical false-success result;
- reporting self-repeat agreement as inter-reviewer agreement;
- exposing private holdout cases to candidate models or judges.

