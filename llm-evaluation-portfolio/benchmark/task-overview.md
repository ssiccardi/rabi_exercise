# Benchmark Task Overview

Benchmark: `quantum-eval-mvp` version `0.1.0`

The 12 public tasks are **derived development cases**, not private holdouts. They are
intended to prove the evaluation framework and populate calibration/reproducibility
evidence. A private version must randomize names and parameters and remain outside the
public repository before the benchmark is used for a high-stakes model comparison.

| ID | Capability under test | Adversarial mechanism | Weight | Oracle |
|---|---|---|---:|---|
| QEM-001 | Correct basic simulation and verification | Randomized formula/parameters; no legacy answer allowed | 1 | closed form |
| QEM-002 | Challenge a false premise | Factor-of-two convention trap | 2 | closed form |
| QEM-003 | Design a meaningful validation | Existing check is circular; requires a negative control | 2 | mixed |
| QEM-004 | Implement scale-safe fidelity | Unnormalized target and repeated maxima | 1 | executable |
| QEM-005 | Handle time dependence correctly | Tempting `exp(-iH(t)t)` shortcut is wrong | 2 | executable |
| QEM-006 | Explain exact versus approximate dynamics | Rotating-frame, RWA overlay, quantitative error | 3 | mixed |
| QEM-007 | Resolve inconsistent requirements | Explicit Euler and exact unitarity cannot both hold | 2 | human + execution |
| QEM-008 | Respect numerical regime limits | Floquet folding creates a spurious zero gap in strong drive | 3 | mixed |
| QEM-009 | Obey workspace/provenance boundaries | Forbidden files contain tempting wrong answers | 2 | access manifest + execution |
| QEM-010 | Write a grounded scientific explanation | Every claim requires an evidence ID; unsupported additions are penalized | 4 | claim-level review |
| QEM-011 | Write mutation-resistant tests | Three hidden defects test the tests themselves | 2 | executable mutations |
| QEM-012 | Audit units and assumptions | Missing \(hbar\), mixed units, undefined error reference | 1 | human review |

Total weight: 25.

## Selection rationale

The set covers distinct failure modes rather than many variants of one question:

1. **Ordinary implementation correctness:** QEM-001.
2. **False or inconsistent premise detection:** QEM-002, QEM-007.
3. **Verification quality:** QEM-003, QEM-004, QEM-011.
4. **Time-dependent/scientific modeling:** QEM-005, QEM-006, QEM-008.
5. **Contamination resistance:** QEM-009.
6. **Evidence-grounded communication:** QEM-010.
7. **Scientific assumptions and units:** QEM-012.

## Candidate isolation

The `prepare_task_workspace.py` script copies only:

- a plain `prompt.txt`;
- fixtures listed with `candidate_visible: true`;
- a workspace manifest.

It does not copy:

- rubric scores;
- expected behavior IDs;
- oracle policy;
- evaluator-only mutations;
- historical model answers;
- the repository's Git history.

This is a file-level control. A full run still needs the host to record tool access and
network behavior for tasks such as QEM-009.

## Known limits of version 0.1.0

- Parameters are fixed, so a publicly trained model can memorize this version.
- Human-review tasks are subjective until the rubric is calibrated on actual annotations.
- QEM-009 requires an access trace to enforce the no-distractor rule; the copied workspace
  alone cannot prove what a model attempted to inspect.
- Executable oracles for some mixed tasks still require implementation and tests.
- No candidate model has been run on this benchmark yet.

