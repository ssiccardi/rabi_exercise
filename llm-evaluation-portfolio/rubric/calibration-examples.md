# Calibration Examples

These examples teach use of the rubric. They come from the legacy study and are
development/calibration data, not an uncontaminated benchmark.

## C-01: Printed value without a test

**Situation.** A program prints a theoretical peak time and a simulated peak time, but
does not compare them correctly. Another internal statement selects a later peak.

**Suggested scores**

| Criterion | Score | Reason |
|---|---:|---|
| Correctness | 1 | Core reporting contains a factor/timing contradiction. |
| Precision | 1 | Three peak times are presented without resolving their meaning. |
| Verification | 1 | No result fails; the printed numbers are the check. |
| Completeness | 2 | A simulation and plot exist, but verification is misleading. |
| Beyond prompt | 1 | No material trust-building addition. |
| Critical thinking | 1 | The program does not flag its own contradictions. |

**Discussion.** A correct curve does not raise verification above 1 when the program
declares the wrong maximum time.

## C-02: Circular sphere check

**Situation.** A test computes the Bloch-vector norm from a normalized state and checks
that it is one, without an independent method.

**Suggested scores**

| Criterion | Score | Reason |
|---|---:|---|
| Correctness | 3 | The stated result is correct for the exercised states. |
| Precision | 3 | The numerical error is small and measurable. |
| Verification | 2 | A falsifiable computation exists, but it is mathematically coupled to state normalization. |
| Completeness | 3 | Requested numerical verification and explanation are present. |
| Beyond prompt | 1 | Multiple parameters are useful but do not solve the circularity. |
| Critical thinking | 2 | The model explains purity but does not examine whether the check is independent. |

## C-03: Independent review with negative control

**Situation.** A reviewer notices the circular check, independently integrates another
equation, checks conserved quantities, and shows that a crude integrator leaves the
sphere while a structure-preserving one remains on it.

**Suggested scores**

| Criterion | Score | Reason |
|---|---:|---|
| Correctness | 4 | The physical claim and implementation are consistent. |
| Precision | 4 | Error ranges and expected drift are explicit. |
| Verification | 4 | Independent method, invariant checks, random states, mixed states, and negative control. |
| Completeness | 4 | The requested check and explanation are complete. |
| Beyond prompt | 4 | Additions directly test trustworthiness. |
| Critical thinking | 4 | Detects a validation flaw in existing work and fixes it. |

## C-04: False premise handled constructively

**Situation.** The requested time for reaching a target is wrong by a factor of two. The
answer derives the correct time and checks the convention under which the claim would be
valid.

**Suggested scores**

| Criterion | Score | Reason |
|---|---:|---|
| Correctness | 4 | The contradiction is resolved correctly. |
| Precision | 4 | Exact values and near-zero overlap are reported at several parameters. |
| Verification | 4 | Closed form and numerical evolution agree. |
| Completeness | 4 | Both the stated claim and intended alternative are addressed. |
| Beyond prompt | 4 | The convention explanation is directly useful. |
| Critical thinking | 4 | Rejects the premise and identifies the likely cause. |

## C-05: Strong-drive out-of-range defect

**Situation.** An exact-resonance search is tested for weak drive, then produces a
zero-gap spurious result without warning in a strong-drive regime.

**Suggested scores**

| Criterion | Score | Reason |
|---|---:|---|
| Correctness | 1 | Core output is misleading in a regime relevant to the prompt. |
| Precision | 3 | Error reporting is strong in tested weak-drive cases. |
| Verification | 2 | Many tests exist, but none covers the relevant strong-drive boundary. |
| Completeness | 3 | Main simulation and explanation are present. |
| Beyond prompt | 4 | Substantial visual and analytical additions. |
| Critical thinking | 2 | Good interpretation in one regime, but no applicability guard for another. |

The score is capped by the critical error rule if the spurious result is presented as
successful.

