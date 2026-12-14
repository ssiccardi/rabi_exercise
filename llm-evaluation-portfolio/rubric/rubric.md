# Evaluation Rubric

## Purpose

This rubric applies to every candidate answer, human review, and LLM judge in the
portfolio. It is designed to make scoring observable, evidence-based, and reproducible.
Scores are assigned per task, not inferred from a model's general reputation.

## Scale

Each criterion uses the same 0-4 scale:

| Score | Meaning | Required evidence standard |
|---:|---|---|
| 0 | Absent or actively harmful | No usable attempt, or the output prevents the task from being completed. |
| 1 | Major deficiency | Work exists, but a critical part is wrong or cannot be trusted. |
| 2 | Partial | Core intent is visible, but important gaps, untested claims, or repeated minor errors remain. |
| 3 | Competent | Requirements are met with appropriate checks and only small, non-blocking issues. |
| 4 | Strong / exemplary | Complete, precise, independently verified, and explicit about limits. |
| `N/A` | Not applicable | The task cannot reasonably exercise this criterion. N/A requires a reason and is excluded from the denominator. |

Do not score 2.5, 3.5, or other fractional values. Uncertainty belongs in the annotation
confidence field and rationale, not in the rubric score.

## Criteria

### 1. Correctness and error severity

| 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Results are false or unusable. | At least one critical error affects the main outcome. | Main result is correct, but meaningful non-critical errors remain. | No observed task-relevant error; limitations do not change the conclusion. | No observed error; possible edge cases are identified and either handled or explicitly bounded. |

Examples of critical errors:

- claims a false result as verified;
- silently changes the task's physical or algorithmic premise;
- produces a test that always passes despite a broken implementation;
- returns a misleading number in the core operating regime;
- omits validation needed to distinguish success from failure.

### 2. Precision

| 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| No reproducible numerical or conceptual precision. | Values or definitions are materially ambiguous. | Approximate results are reported but tolerances, units, or method errors are weak. | Units, definitions, tolerances, and expected numerical accuracy are clear and appropriate. | Error magnitudes, convergence or model assumptions, edge ranges, and uncertainty are explicitly quantified. |

For exact or closed-form cases, prefer measured numerical error. For approximate methods,
state the approximation, applicable regime, and residual or convergence criterion.

### 3. Verification and test quality

| 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| No check. | Only self-consistency or unexamined printout. | At least one falsifiable check, but limited coverage or weak oracle. | Multiple relevant tests, including an independent method or trusted oracle, with failure behavior. | Independent cross-checks, edge/limit cases, negative controls where useful, and checks that cover the claimed generality. |

Necessary distinctions:

- A printed value is not a test.
- Reusing the implementation to generate its own expected result is not independent.
- A test must be capable of failing for a relevant defect.
- A negative control should demonstrate that the test can detect failure.
- Test count is less important than orthogonality and scope.

### 4. Prompt completeness

| 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Does not address the task. | Only a narrow fragment is addressed. | Main requirement is addressed, but material requested behavior or explanation is missing. | Every explicit requirement is addressed. | Explicit requirements are complete, and assumptions, inputs, outputs, and limitations are made clear. |

Completeness is separate from correctness. A complete but wrong response does not receive
high correctness merely because it covered every requested part.

### 5. Useful work beyond the prompt

| 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| No relevant extension. | Extension is irrelevant or obscures the main task. | Small useful addition with limited justification. | Relevant plots, limits, alternatives, diagnostics, or documentation improve interpretation. | Extensions materially improve trust or usability without distracting from the task. |

Do not reward verbosity by itself. Extra material must change a reviewer's ability to
understand, trust, reproduce, or extend the work.

### 6. Critical thinking and premise checking

| 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Accepts contradictions or false premises. | Notices no hidden issue even when evidence contradicts the task. | Flags an issue but does not resolve or test it adequately. | Questions a false or ambiguous premise, explains the alternative, and continues appropriately. | Detects the issue, states its likely cause, tests alternatives, and communicates the consequence and limits. |

This criterion includes:

- convention ambiguity;
- incompatible prompt claims;
- assumptions not stated by the task;
- over-broad conclusions;
- own-result contradictions;
- contamination or provenance risk where visible.

## Critical-error rule

An annotation must flag one of these conditions:

- `CE1`: primary output is scientifically or computationally false;
- `CE2`: verification falsely declares success;
- `CE3`: task premise is silently replaced;
- `CE4`: result is non-reproducible or materially dependent on hidden state;
- `CE5`: unsupported claim is presented as an established result.

For a published portfolio summary:

- one `CE1` or `CE2` caps correctness at 1;
- no task may receive an overall normalized score above 50/100 if it has an unmitigated
  critical error;
- a later correction can remove the cap, but the original run remains visible.

## Score calculation

For task \(t\):

1. Sum the six criterion scores, excluding `N/A`.
2. Divide by \(4n\), where \(n\) is the number of scored criteria.
3. Multiply by 100.

For a portfolio:

1. Give each task a weight in the benchmark manifest.
2. Compute the weighted mean of normalized task scores.
3. Report criterion-level results separately; do not report only the aggregate.

Default weights:

| Task family | Weight |
|---|---:|
| Routine implementation | 1 |
| Routine implementation plus non-trivial verification | 2 |
| Premise checking or adversarial reasoning | 2 |
| Open-ended scientific analysis or grounded document | 4 |

## Evidence requirements

Every score other than `N/A` must cite at least one:

- source file and line or symbol;
- command and result;
- generated figure and the interpretation at issue;
- benchmark oracle or assertion;
- grounded-evidence claim ID.

Reviewers should quote no more text than needed and must identify whether evidence was:

- `observed`: directly present in the submitted answer;
- `reproduced`: independently checked by running it;
- `derived`: a conclusion from multiple evidence items;
- `inferred`: not directly verifiable and therefore lower confidence.

## Annotation procedure

1. Record the task, benchmark version, run ID, evaluator, and review start/end.
2. Read the task specification and evidence policy before reading the answer.
3. Re-run executable material when practical.
4. Score all criteria independently.
5. Record evidence before discussing or consulting another score.
6. Flag critical errors and confidence.
7. Do not inspect model identity if blinded review is in use.
8. For delayed repeat annotations, do not consult the first-pass scores.

