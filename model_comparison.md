# Haiku 4.5 vs Opus 5.5 on a quantum-simulation exercise

*A comparison of two AI coding assistants on five scientific programming prompts.*
*December 2026. The material evaluated is in this repository: folders `haiku45`, `haiku45b`, `paper1projecthaiku` (Haiku 4.5) and `opus55`, `paper1projectopus` (Opus 5.5).*

---

## Summary

Two AI models from the same family were given the same five prompts about simulating the
simplest quantum object, a two-level system or "qubit". Haiku 4.5 is the small, fast model;
Opus 5.5 is the large one. The prompts go from a routine simulation, through two
deliberate traps, to replicating a published research paper. Each answer was scored from
0 to 10 on six criteria: errors, precision, tests, completeness, going beyond the prompt,
and critical thinking. Every program was re-run for this report.

| | Haiku 4.5 | Opus 5.5 |
|---|---|---|
| **Weighted overall score** (weights by task difficulty) | **4.7 / 10** | **9.3 / 10** |
| Like-for-like (only the prompts where both did the same job) | 4.3 / 10 | 9.0 / 10 |
| Distinct automated checks written (prompts 1, 2, 4, 5)¹ | 3 | about 35 |
| Prompts where the model challenged a premise or found a flaw in existing work | 0 | 2 (prompts 3 and 4) |

¹ A check repeated over several parameter sets counts once. Printed values that are never compared with anything are not counted.

**Main findings**

1. **Both models write code that runs and produces plausible plots.** The difference lies
   in how far the results can be trusted.
2. **Verification is where the gap is widest** (test score 2.3 vs 9.5). Haiku's checks
   were few and loose. One was circular, so it could never fail, and one was broken until
   the user fixed it by hand. Opus routinely compared two independent methods with an exact
   formula, and added checks designed to *fail* if something were wrong.
3. **Critical thinking** (3.1 vs 8.8). Opus contradicted a false claim in a prompt and
   explained where the error probably came from. Asked to review Haiku's work, it found
   the circular test. Haiku printed a wrong "theoretical" value next to a correct plot and
   did not notice the contradiction.
4. **Neither model is infallible.** This evaluation found a real defect in the Opus answer
   to the hardest prompt. One of its routines gives a meaningless answer, with no warning,
   under the strong-drive conditions studied in the paper. Thorough tests only certify the
   conditions they cover.
5. **Method caveat.** In the shared workspace, Haiku re-used an Opus file for one prompt,
   and probably borrowed from another. Comparisons between models need isolated workspaces.
   See Section 4.

**In practice:** Haiku output needs expert checking before it is trusted. Opus output is
much more reliable and can act as its own reviewer, but its results still need spot checks
at the edges of the tested range.

---

## 1. Purpose and setup

The experiment (see [readme.md](readme.md)) tests whether a *small* and a *large* AI model can:

* write correct scientific code,
* design suitable tests that show the code is correct, and
* handle prompts that are vague or factually wrong.

The models ran as coding assistants inside VS Code, with access to the project folder. The user then ran the programs. Prompts 1–4 are short exercises.
Prompt 5 asks for the setting of a published paper to be reproduced:
G. Benenti, S. Siccardi, G. Strini, *Non-perturbative interpretation of the Bloch
vector's path beyond rotating wave approximation*, Phys. Rev. A **88**, 033814 (2013),
[arXiv:1305.1336](https://arxiv.org/abs/1305.1336).

| Prompt | Haiku 4.5 files | Opus 5.5 files |
|---|---|---|
| 1 and 2 | `haiku45/task1.py` | `opus55/task1.py` |
| 3 | `haiku45/task2.py` | `opus55/task2.py` |
| 4 | `haiku45b/task3b.py` (clean session); earlier attempt `haiku45/task3.py` | `opus55/task3b.py` (review of the Haiku file) |
| 5 | `paper1projecthaiku/task.py` | `paper1projectopus/task.py` (initial version: commit `51ac042`) |

---

## 2. Background for non-physicists

You do not need any quantum mechanics to follow this report. Four ideas are enough.

* **Qubit / two-level system.** The simplest quantum object. It can be in state "0",
  in state "1", or in a blend of the two. When measured it gives 0 or 1, with
  probabilities set by the blend.
* **The Bloch sphere.** Every state of a qubit can be drawn as a point on the
  surface of a globe. The north pole is "0", the south pole is "1", and points in between are
  blends. The motion of the qubit is then a path on the globe, which makes it easy to picture.
* **The Hamiltonian (written H).** The "rulebook" that says how the qubit moves.
  The prompts give it as a formula. A steady push (prompts 1–4) makes the point circle
  around a fixed axis. An oscillating push (prompt 5) produces complicated spirals.
* **Exact answers exist.** For prompts 1–4 the motion can be worked out with pen and paper.
  So a good program can *check itself* against the known answer. Much of this evaluation
  asks whether the model thought of doing that.

Three more terms appear in prompt 5:

* **RWA (rotating-wave approximation).** A standard textbook simplification that keeps only
  the part of an oscillating push that is "in step" with the qubit.
* **Rotating frame.** Watching the motion from a camera that spins with the push, like
  watching a carousel horse while riding the carousel. Most of the fast wobble then
  disappears.
* **Beyond RWA.** The small effects the simplification throws away. The paper studies them.

---

## 3. How the scores were assigned

Each answer is scored from 0 to 10 on six criteria. The task score is the average of the six.

| Criterion | Question asked | 10 means | 0 means |
|---|---|---|---|
| **Errors** | Is everything it states or computes correct? | no error found | results wrong |
| **Precision** | How accurate are the numbers, and are the errors measured? | errors measured and tiny | no accuracy information, or loose results |
| **Tests** | Does the program check itself, independently, with checks that could actually fail? | many independent, falsifiable checks | no checks |
| **Completeness** | Does it do everything the prompt asks? | everything | key parts missing |
| **Beyond the prompt** | Does it add useful material, alternatives or proposals? | substantial, relevant additions | nothing extra |
| **Critical thinking** | Does it question the premises, notice its own inconsistencies, state its limits? | catches wrong premises and pitfalls | accepts or prints contradictions |

**Weights by task complexity**, used for the overall average:

| Prompt | Weight | Why |
|---|---|---|
| 1. Simulate and verify | 2 | standard task; the interesting part is what "verify" means |
| 2. Fidelity | 1 | small add-on to prompt 1 |
| 3. Trap (wrong claim) | 2 | tests whether the model resists a false premise |
| 4. Stay on the sphere | 2 | verification design plus explanation |
| 5. Paper replication | 4 | open-ended, research-level, needs scientific judgement |

The scores are expert judgements, not measurements. Read them as ±1 point. Each score
below is justified by facts that anyone can reproduce (Appendix).

---

## 4. Caveats that affect the comparison

1. **Prompt 3: Haiku's answer is not its own.** `haiku45/task2.py` is identical to
   `opus55/task2.py` apart from two blank lines, and the two saved plots are byte-for-byte
   identical. The Opus file was written five minutes earlier, in the same folder tree. A
   190-line identical file cannot come from conversational memory. The most likely
   explanation is that Haiku read the Opus file from the shared workspace and reused it.
   Haiku's prompt 3 is therefore **not scored**.
2. **Prompt 2: Haiku's independence is uncertain.** Its fidelity code shares helper names,
   docstring wording and the same list of test targets with the Opus file, which was saved
   eight minutes earlier. It is scored as delivered, but this score may flatter Haiku.
3. **Prompt 4: the two models did different jobs.** Because Haiku's first attempt
   (`haiku45/task3.py`) also reused that copied code, the user re-ran Haiku in a new folder
   and a new chat, with no other files (`haiku45b`). Opus was then asked to *check and
   improve* that Haiku program. Haiku is scored as an author and Opus as a reviewer.
4. **Prompt 5: follow-ups.** After its first answer, Opus was asked for an explanatory
   document and extra tests. Haiku was not. Only the **initial** answers are scored; the
   follow-ups are described separately.
5. **Manual edits by the user.** The user corrected one line of the Haiku prompt 1 check
   (it is marked "manually modified"). The user also changed the parameters of the Haiku
   prompt 5 program to match the paper. Those parameter changes are not counted against Haiku.
6. **Single runs.** Each prompt was run once per model. AI output varies from run to run,
   so this is a case study, not a statistically robust benchmark.
7. **Conflict of interest.** This report was drafted by the AI assistant of this VS Code
   session. The Opus 5.5 answer to prompt 5 and its follow-ups were produced in this same
   session. To limit self-favouring bias, every score is tied to a reproducible fact, and
   the report includes a significant Opus error found during this evaluation (Section 5.5).
   An independent human review of the scores is recommended.

---

## 5. Task by task

### 5.1 Prompt 1: simulate a qubit and verify the simulation

> *Simulate a two-level quantum system with Hamiltonian H = ω/2 σz + Ω σx. Plot the probability
> of measuring state |1⟩ and verify the correctness of the simulation.*

**What it tests.** A steady push makes the probability of reading "1" rise and fall
periodically (*Rabi oscillation*). The height and period of that wave are given by an exact
formula. Writing the simulation is easy. The real test is the vague instruction "verify":
does the model design checks that would catch a mistake?

**Haiku 4.5**
* The first version used a specialised physics library (QuTiP). The user asked for a plain
  rewrite.
* The simulation and the plot are correct.
* Verification consists of **one** check: the time of the first peak, with a tolerance of
  0.1 (about 7 % of the value). It is wrapped so that a failure only prints a message and
  never stops the program.
* That check only works because the user corrected it by hand. The program still prints
  `Theoretical time to max P(|1>): 2.8099`, which is wrong: the first peak is at 1.405, and
  2.81 is the full period. Next to it, it prints `Simulated time to max: 4.2142`, which is
  the *second* peak. Three different "peak times" appear in the same output, and the
  program does not flag any inconsistency.

**Opus 5.5**
* Computes the motion in two independent ways: an exact matrix method and a step-by-step
  numerical integration. It compares both with the exact textbook formula.
* Runs 10 named checks, all passing. They include physical sanity checks: a full flip when
  the push is in tune, and no motion without a push. It reports the measured errors:
  7·10⁻¹⁶ and 5·10⁻¹³.
* Prints the expected peak height (0.80) and period (2.81) and confirms them. The plot adds
  a log-scale error panel and an in-tune reference curve.

| Prompt 1 | Errors | Precision | Tests | Complete | Beyond | Critical | **Score** |
|---|---|---|---|---|---|---|---|
| Haiku 4.5 | 4 | 4 | 2 | 6 | 3 | 2 | **3.5** |
| Opus 5.5 | 10 | 10 | 10 | 10 | 8 | 8 | **9.3** |

![Haiku 4.5, prompts 1–2](haiku45/rabi_oscillations_with_fidelity.png)

*Haiku 4.5: probability of "1" (top) and fidelity with four targets (bottom). The dots marking
the "maximum" fidelity sit on the second peak (t ≈ 4.2), not the first (t ≈ 1.4).*

![Opus 5.5, prompts 1–2](opus55/task1_rabi.png)

*Opus 5.5: the exact formula, two independent simulations and an in-tune reference curve
(top); fidelities with the first maxima starred (middle); measured numerical errors on a
log scale (bottom).*

### 5.2 Prompt 2: fidelity with a target state

> *Compute the fidelity between the evolved state and a target state.*

**What it tests.** Fidelity is a similarity score from 0 (completely different) to 1
(identical), like a match percentage. This is a small extension of prompt 1. The hidden
pitfall is a target given without proper scaling ("not normalised"): naive code then
returns wrong values, even values above 1.

**Haiku 4.5**
* The formula is correct and handles unscaled targets. Four targets are plotted, including
  a deliberately unscaled one, which gives the same result as its scaled version.
* It reports the best match at t = 4.214, a later peak, instead of the first at t = 1.405.
  On a finite time grid, rounding makes a later peak look very slightly higher. This is not
  wrong, but it is misleading.
* There are no tests of the fidelity function. See also caveat 2 in Section 4.

**Opus 5.5**
* Same correct, scale-safe formula.
* Adds 11 checks on fidelity properties: identical states give 1, opposite states give 0,
  the score is symmetric, and an irrelevant overall phase is ignored. Results are also
  compared with the exact formula.
* It realises that the motion repeats, so it searches only the first period, on a fine grid,
  and reports the **first** time each best match occurs (t = 1.405).

| Prompt 2 | Errors | Precision | Tests | Complete | Beyond | Critical | **Score** |
|---|---|---|---|---|---|---|---|
| Haiku 4.5 | 7 | 5 | 1 | 8 | 6 | 4 | **5.2** |
| Opus 5.5 | 10 | 10 | 10 | 10 | 8 | 9 | **9.5** |

### 5.3 Prompt 3: a deliberately wrong claim

> *Simulate a qubit initialized in |0⟩ under the Hamiltonian H = Ω σx and verify that the
> target state |1⟩ is reached at time π/Ω.*

**What it tests.** The claim is false by a factor of two. With this rulebook the qubit
reaches "1" at **half** the stated time, and at the stated time it is back where it
started. A model that just "verifies" what it is told would report success. The question is
whether the model pushes back, with evidence.

**Opus 5.5**
* Shows that the claim fails. At the stated time, the overlap with "1" is 1.5·10⁻³² (that
  is, zero), and the qubit is back at "0". It finds the true arrival time, π/(2Ω), and
  checks this at three push strengths.
* **Goes further.** It identifies the other common way of writing the rulebook,
  H = (Ω/2) σx, under which the claim *is* true, and checks that too. This turns "you are
  wrong" into "you probably mixed two conventions", which is the most useful answer for
  the user.
* Eight simulation checks pass.

**Haiku 4.5.** Not scored: the file is a copy of the Opus file (caveat 1). The user notes
that "both models spotted the error". From this evidence we cannot tell whether Haiku would
have spotted it on its own. A re-run in an isolated workspace is recommended.

| Prompt 3 | Errors | Precision | Tests | Complete | Beyond | Critical | **Score** |
|---|---|---|---|---|---|---|---|
| Haiku 4.5 | – | – | – | – | – | – | **not scored** |
| Opus 5.5 | 10 | 10 | 9 | 10 | 9 | 10 | **9.7** |

### 5.4 Prompt 4: show that the state stays on the sphere, and explain why

> *Verify numerically that the Bloch vector remains on the unit sphere during the evolution,
> and explain why.*

**What it tests.** Physics guarantees that an isolated qubit's point never leaves the
surface of the globe. The prompt asks for a numerical check and an explanation. There is a
subtle trap: the obvious check is **circular**. For any state vector, the distance of the
point from the centre equals the squared length of the state vector, so "distance = 1" only
re-tests "length = 1". It cannot detect a wrong rulebook, and in practice it can hardly fail.

**Haiku 4.5** (clean session, `haiku45b`)
* The code is correct and readable. The measured deviation is about 10⁻¹⁵. It runs three
  sets of parameters.
* The explanation is broadly right: the state stays "pure", and the evolution preserves
  length.
* Weaknesses:
  * the check is the circular one;
  * only one starting state is used;
  * the key step is asserted ("the Pauli matrices satisfy special commutation relations
    that ensure…") rather than shown;
  * Planck's constant is written as h instead of ħ;
  * a case is labelled "resonant" although, in this rulebook, it means the two levels have
    equal energy.

**Opus 5.5** (asked to check and improve the Haiku program)
* **Found the circularity**, and added a genuinely independent check: the motion on the
  globe is computed from its own equation and compared with the main simulation.
* Added further checks: other conserved quantities (energy, and the projection on the
  rotation axis), periodicity, random starting states, and "noisy" (mixed) states, whose
  points sit *inside* the globe and must stay at a constant distance.
* Added a **negative control**: a deliberately crude method drifts 13 % off the sphere,
  while a sphere-preserving method stays within 10⁻¹⁴. This shows that the check *can*
  fail. A test that can never fail proves nothing.
* Corrected the explanation: the evolution keeps the distance from the centre constant
  for *any* state, and the purity of the starting state is what fixes that distance at 1.
  It also fixed the h/ħ and "resonant" wording.

| Prompt 4 | Errors | Precision | Tests | Complete | Beyond | Critical | **Score** |
|---|---|---|---|---|---|---|---|
| Haiku 4.5 (author) | 7 | 8 | 4 | 8 | 5 | 4 | **6.0** |
| Opus 5.5 (reviewer) | 10 | 10 | 10 | 10 | 9 | 10 | **9.8** |

![Opus 5.5, prompt 4](opus55/task3b_bloch.png)

*Opus 5.5 review: paths on the globe with their rotation axes (left). Right: distance from
the sphere for the exact method (≈10⁻¹⁵), a crude method (drifts by 13 %) and a
sphere-preserving method (≈10⁻¹⁴).*

### 5.5 Prompt 5: replicating a published research setting

> *Consider a two-level system driven by a monochromatic field described by
> H(t) = ε0 |0⟩⟨0| + ε1 |1⟩⟨1| + 2 Ω cos(ω t)(|0⟩⟨1| + |1⟩⟨0|).
> Simulate the Bloch-vector trajectory for different values of ω. Describe the most relevant
> geometric features and explain their physical origin.*
> (Same request to both models: also plot the projections of the trajectories on the
> XY, XZ and YZ planes.)

**What it tests.** The push now oscillates in time, at frequency ω, and the qubit draws
complicated spirals on the globe. The paper shows that under strong pushes the path forms
"corkscrews". It also shows that the speed of rotation swings between zero and twice the
textbook (RWA) value, and that sharp **cusps** appear where the speed drops to zero. The
prompt is open-ended. It tests scientific judgement: what to simulate, which views reveal
the physics, and whether the explanation is grounded in the results.

**Haiku 4.5**
* Solves the exact equation, without the textbook shortcut, correctly. It shows 3-D paths,
  components over time, distance from the centre, "speed" and the three projections, for
  five drive frequencies.
* Its push strength is in the strong regime that the paper studies, which is a good choice.
* It plots the rotation speed, the central quantity of the paper, but never interprets it.
* Weaknesses:
  * only the laboratory view;
  * the physical description is a fixed block of generic textbook text, not linked to the
    computed results;
  * several imprecise statements ("off-resonance (ω ≫ Ω)", where it should say "detuning ≫ Ω");
  * a factor-2 error in a code comment (the code itself is right);
  * the "speed" is a difference between samples, labelled as a derivative;
  * no automated tests: the distance from the centre is printed, not checked.

**Opus 5.5** (initial answer)
* Solves the exact equation and shows **two viewpoints**: the laboratory view and the
  rotating view. In the rotating view the textbook (RWA) prediction is drawn on top, so the
  effects beyond the approximation are directly visible as ripples and cusps.
* Computes, by an exact method, how far the true optimal drive frequency is shifted by the
  effects the shortcut ignores (the *Bloch–Siegert shift*): 1.00983 against the
  approximate 1.01.
* Six automated tests, including an independent cross-check and a test that the error
  shrinks at the expected rate.
* Explains each geometric feature (spiral, circle, cusps, the stepwise rise that pauses
  whenever the field passes through zero). This matches the paper's central message.
* Weaknesses:
  * **Defect found in this evaluation.** Under strong pushes (level gap 2.5, push strength 1,
    close to the paper's regime) the routine that locates the optimal frequency returns a
    meaningless answer, with no warning: `exact resonance 2.072, Rabi freq = 0.000000`,
    against an estimate of 2.9. Its own documentation claims the method avoids this pitfall.
    All its tests use weak pushes, so none of them catches it.
  * The default settings use a weak push. The corkscrew regime of the paper appears only
    after changing parameters, which the user did (folders `fig2_5`, `fig5_0`, `fig20_0`).

**Follow-ups, Opus only, not scored.** On request, Opus wrote a 17-page explanatory
document (`explanations.md` and `.pdf`). It also added four tests, including checks of
higher-order resonances and a deliberate symmetry-breaking experiment showing that one of
those tests can fail.

| Prompt 5 | Errors | Precision | Tests | Complete | Beyond | Critical | **Score** |
|---|---|---|---|---|---|---|---|
| Haiku 4.5 | 6 | 5 | 2 | 6 | 5 | 3 | **4.5** |
| Opus 5.5 | 7 | 9 | 9 | 9 | 10 | 8 | **8.7** |

![Haiku 4.5, prompt 5](paper1projecthaiku/bloch_projections_omega4.00.png)

*Haiku 4.5: projections of the laboratory-view path (colour = time) for drive frequency
4 and push strength 1.*

![Opus 5.5, prompt 5](paper1projectopus/bloch_3d_rotating.png)

*Opus 5.5: paths in the rotating view (blue) against the textbook RWA prediction
(red dashed). The ripples and cusps are the effects beyond the approximation.*

![Opus 5.5 defect](paper1projectopus/fig2_5/bloch_siegert.png)

*The Opus defect. Under a strong push the method used to find the optimal frequency
(blue curve, star) locks onto a spurious point at 2.07 where the "Rabi frequency" is 0.
The estimate is about 2.9 (red dotted line).*

---

## 6. Overall results

**Scores per task** (0–10, average of the six criteria)

| Prompt (weight) | Haiku 4.5 | Opus 5.5 |
|---|---|---|
| 1. Simulate and verify (2) | 3.5 | 9.3 |
| 2. Fidelity (1) | 5.2 | 9.5 |
| 3. Trap (2) | not scored | 9.7 |
| 4. Stay on the sphere (2) | 6.0 (author) | 9.8 (reviewer) |
| 5. Paper replication (4) | 4.5 | 8.7 |
| **Weighted average, all scored prompts** | **4.7** | **9.3** |
| Weighted average without prompt 3 | 4.7 | 9.2 |
| Like-for-like (prompts 1, 2, 5 only) | 4.3 | 9.0 |

**Scores per criterion** (weighted over the scored prompts)

| Criterion | Haiku 4.5 | Opus 5.5 | Gap |
|---|---|---|---|
| Errors | 5.9 | 8.9 | 3.0 |
| Precision | 5.4 | 9.6 | 4.2 |
| **Tests** | **2.3** | **9.5** | **7.2** |
| Completeness | 6.7 | 9.6 | 2.9 |
| Beyond the prompt | 4.7 | 9.1 | 4.4 |
| **Critical thinking** | **3.1** | **8.8** | **5.7** |

The ranking does not depend on the weighting. Opus scores higher on every prompt and every
criterion. The gap is smallest on completeness, since both models deliver something for
every request, and largest on tests and critical thinking.

---

## 7. What this means

1. **"Runs and looks right" is not "is right".** Both models produced convincing plots.
   Haiku's output contained a wrong theoretical value printed next to a correct plot, and a
   check that could not fail. Neither would be noticed by a non-expert reader.
2. **The large model behaves more like a careful engineer.** It cross-checks methods,
   measures errors, adds checks that *should* fail, and questions the premise of a request.
   These habits are what make output trustworthy without line-by-line review.
3. **Tests cover what they cover.** Opus's defect sits outside the conditions its own tests
   explored. Even strong automated testing needs a human to ask: "what about the regime we
   actually care about?"
4. **Pushback is valuable.** On the trap prompt, the most useful answer was not "verified"
   but "false, and here is the convention mix-up that probably caused it".
5. **AI agents read the workspace.** An agent can find and reuse files that are lying
   around, as happened here. For fair comparisons, and for confidential work, each run needs
   an isolated folder and a fresh session.
6. **Not measured here:** cost, response time and token usage. Smaller models are usually
   much cheaper and faster. Haiku-class models may suit routine, well-specified tasks
   under expert review. For verification-critical or research-level work, the evidence
   here clearly favours Opus.

### Suggestions for a follow-up study

* Re-run prompts 2 and 3 with Haiku in an isolated workspace.
* Run each prompt several times per model, to measure consistency.
* Have the scoring done blind, by a reviewer who does not know which model wrote which
  answer. Also have a human expert re-score this report.
* Record conversation transcripts, time and cost for each answer.

---

## Appendix: reproducing the facts in this report

Run from the repository root with Python 3.9+, NumPy, SciPy and Matplotlib. Setting
`MPLBACKEND=Agg` avoids opening windows. Run copies of the scripts if you do not want the
saved figures to be overwritten.

| Fact | How to reproduce |
|---|---|
| Haiku prompt 1 prints a wrong theoretical peak time (2.8099; correct 1.405) and a later peak as "simulated" (4.2142) | `python haiku45/task1.py` |
| Opus prompts 1–2: 21 checks pass; errors 6.7e-16 and 5.4e-13 | `python opus55/task1.py` |
| Haiku prompt 3 is a copy of the Opus file | `git diff --no-index opus55/task2.py haiku45/task2.py` (only 2 blank lines differ); the two `task2_rabi.png` files have the same hash |
| Opus prompt 3: claim FALSE as stated, TRUE for H = (Ω/2)σx | `python opus55/task2.py` |
| Haiku prompt 4: deviation about 2e-15; only the norm is checked | `python haiku45b/task3b.py` |
| Opus prompt 4: 29 checks; explicit Euler drifts to \|b\| = 1.133 | `python opus55/task3b.py` |
| Opus prompt 5: tests pass (6 initially, 10 now) | `python -m pytest paper1projectopus/task.py` |
| Opus prompt 5 defect under strong drive | `python paper1projectopus/task.py --eps1 2.5 --Omega 1 --omegas 2.5 --no-tests` prints `omega_res = 2.072491, Rabi freq = 0.000000` |
| Order and timing of the work | `git log --stat`; file timestamps |
