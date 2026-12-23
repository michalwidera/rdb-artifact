# Machine status of the proofs

A supplement to the [roadmap of the paper](readme.md). It records what [Lean 4 with Mathlib](vocabulary.md#lean) checks in Theorem 4.3, in its transfer to public outputs and in the rules of Table 1, what is an assumption or definition of the model, and what stays outside the model. Section, theorem, equation and table numbers follow the compiled PDF of the paper. Terms are explained in the [vocabulary](vocabulary.md).

**Revision.** This file describes the engine pin `c4e3eddf` of this package ([`MANIFEST.md`](../MANIFEST.md) §1). Proof mode ([`REPRODUCE.md`](../REPRODUCE.md) §6) checks every theorem named below. The complete per-theorem inventory (269 theorems, 142 engine-tested, 0 uncovered) is in the *Formal proofs* section of [`MAP.md`](../MAP.md).

<a id="machine-status-thm-4-3"></a>
## Machine status of Theorem 4.3

In the paper: the paragraph after the proof of Theorem 4.3 (Section 4.2) and Section 10 ("Scope of the machine evidence"). The Lean files live in `retractordb/math_proofs/Profs/`. [Lean 4 with Mathlib](vocabulary.md#lean) proves properties over unbounded integers. The "Engine" column names the `ProofOracle.<name>` unit test in `retractordb` that compares the C++ implementation against the model on a finite grid - a differential test, not a proof about the C++ code.

| Claim | Status | Lean (file: theorem) | Engine (`ProofOracle.*`) |
|---|---|---|---|
| At the interleave node R1 preserves the interval, the origin and the indexed records | proof | `ShiftMatching`: `shift_matching_values`; `CausalShift`: `causal_shift_matching` | `shift_matching_values`, `causal_shift_matching` |
| The tail of the right side is no longer; the inequality can be strict (tails 2 and 0) | proof | `ShiftMatching`: `shift_matching_tail`, `tail_can_be_strict` | `exact_tail_rewrite`, `tail_can_be_strict` |
| The tail (`Lat`) does not grow at any downstream node, public outputs included | proof in the plan model built from the operators of Table 1 | `PlanComposition`: `plan_tail_mono`; operators in `PlanInstances` | `plan_tail_mono` |
| The values (`Val`: interval, origin, records) are equal at every unchanged downstream node, public outputs included | proof in the plan model, under the assumption `EvalLocal` | `PlanValues`: `r1_plan_admissible` (from `plan_substitution` and `r1_frontier`) | `r1_plan_admissible` (a chain of the operators of Table 1) |
| Record `n` is produced at time `(n+1+W)·Δ` | **definition of the model** (`emitTime`), not a result | `PlanComposition` | `plan_emission_schedule` |
| A record depends only on the records the node reads (`EvalLocal`); counterpart of the `VAR`-free fragment in Thm. 4.3 | **assumption**, not a result; `VAR` and `DO SET` break it | `PlanValues` | - |
| Schema, gaps and the materialization contract; the R1 pass in the compiler (the proof compares two plans); R2; `VAR` and `DO SET` (see *`VAR` state* below); ad hoc queries; plan reload; history eviction; late real-time slots; jitter of `DEVICE` sources | **outside the model** | - | - |

**Axiom audit.** `AxiomCheck.lean` (run by `render.sh`, which prints the Polish status line `AKSJOMATY: OK`, i.e. "axioms: OK") verifies that every theorem in `Profs.*` - including `r1_plan_admissible`, `plan_rules_least`, `plan_tail_mono` and `plan_defined_iff_origin` - depends only on the standard Mathlib axioms `propext`, `Classical.choice` and `Quot.sound` (no `sorry`, custom axioms or `native_decide`).

<a id="var-state"></a>
**`VAR` state, outside the paper.** Since the engine pin `c4e3eddf` the snapshot also holds `Profs/VarTail.lean` (27 theorems, 16 engine-tested), a separate extension of the plan model in which a record reads the variables as they were before its emission slot. `unique_run` proves that a plan and its declarations determine one state history, and `r1_stateful_admissible` gives conditions under which an R1 rewrite keeps that history and the records of the unchanged nodes. The paper does not use it: Theorem 4.3 stays a statement about the `VAR`-free fragment, the table above describes the model of `PlanValues`, and the compiler still skips R1 in every plan that declares a `VAR` variable ([`examples.md`](examples.md#example-r1)). Its assumptions and limits are in [`REPRODUCE.md`](../REPRODUCE.md) §6.

<a id="machine-status-table-1"></a>
## Machine status of the rules of Table 1

**In short:** every origin and tail rule of Table 1 and their composition across a plan are proved in Lean for the availability model, including `Θ` and `~Θ` over every input the compiler accepts.

The theorems cover read maps of the affine form `(n·p + c)/q`. Tuple reductions share the read map of projection and are covered by `projectionTail_exact`. The core model computes over unbounded integers.

**Layer A (checked C++ arithmetic).** `Profs/CppArith.lean` and `Profs/EngineRules.lean` transcribe the functions of `SOperations.hpp` (read maps, tail rules, AGSE origin and helpers) into Lean, preserving evaluation order in checked `int`, `int64` and `__int128` arithmetic where overflow or division by zero returns `none`. Each theorem proves that under explicit range preconditions the transcription equals the unbounded model definition (saturating at `INT64_MAX` where the code saturates). These theorems reason about the Lean transcription, not the C++ source directly; faithfulness is checked by code review and by `ProofOracle.<f>Cpp_table` on a grid including `INT_MAX` and `INT64_MAX`, so the claim that the engine's read maps have the affine form remains test-backed. `std::gcd` is modelled as `Int.gcd`.

**The interval relation of the de-interleaves.** Linking the rules for `Θ` and `~Θ` to the read maps `Div` and `Mod` requires `s = t·o/(t+o)`. The compiler (`resolveStreamIntervals` in `compiler.cpp`) establishes this by assigning the de-interleave output the interval `t = s·o/(o-s)` and rejecting any plan with `o ≤ s`. `dehash_interval_inverse` proves that the required relation follows algebraically; that the compiler enforces this rule is confirmed by the test `ProofOracle.dehash_interval_inverse`, not by a proof.

**Machine arithmetic and whole-plan execution.** In the C++ engine, the rules compute in `int64` and `__int128`, and the compiler rejects any plan whose tail, logical origin or history capacity exceeds 32-bit bounds. Whole-plan propagation (`computeStartupLatency()`, `computeLogicalOrigin()`, `processRows()`, outside Layer A) is checked by the independent oracle (Section 5) and `ProofOracle` tests, not by a formal proof.

In the paper, Section 5 names the interleave tail checks explicitly and Section 10 summarizes the exactness of the remaining Table 1 rules without theorem names. The paper bases the agreement of the implementation with the rules on the independent oracle of Section 5 (10,010 plans per seed, two seeds, full agreement in all nine operator kinds). The "Engine" column lists the `ProofOracle` tests comparing `SOperations.hpp` and compiled RQL plans against tables generated from the Lean definitions.

| Rule | Lean (file: theorem) | Engine (`ProofOracle.*`) | Notes |
|---|---|---|---|
| Interleave tail: phase maximum ([phase form](vocabulary.md#phase-form), eq. 9) is the least tail | `InterleaveTailExact`: `exactInterleaveTail_exact` | `exactInterleaveTail_exact` | in Section 5 |
| Interleave tail: phase form (9) equals [closed form](vocabulary.md#closed-form) (10) | `InterleaveTailExact`: `exactInterleaveTail_closed` | `exactInterleaveTail_closed` | in Section 5; for two declared sources the tail is >= 1 (`exactInterleaveTail_declared_pos`) |
| Interleave origin | `CausalShift`: `interleaveOrigin_le_iff` | `interleaveOrigin_le_iff` | origin-threshold shift step of Thm. 4.3: `interleaveOrigin_shift` |
| Shift: reading `n-m`, origin `O_S+m`, tail `max(0, W_S-m)` | `CausalShift`: `causalShift_read`, `causalShift_tail_exact`; `PlanInstances`: `shift_originRule` | `causalShift_read`, `causalShift_tail_exact`, `plan_defined_iff_origin` | |
| Projection | `StartupBoundaries`: `projectionTail_exact` | `projectionTail_exact` | covers tuple reductions |
| Stream sum | `StartupBoundaries`: `sumTail_exact`, `sumOrigin_le_iff` | `sumTail_exact`, `sumOrigin_le_iff` | |
| Difference `δ` | `StartupBoundaries`: `subtractTail_exact` | `subtractTail_exact` | |
| De-interleaves `Θ` and `~Θ` | `StartupBoundaries`: `thetaTail_exact`, `nthetaTail_exact`, `dehash_interval_inverse`, `theta_ratio_compiler`; `PlanInstances`: `theta_leastTail_compiler`, `ntheta_leastTail_compiler`; `EngineRules`: `thetaStartupLatencyCpp_exact_compiler`, `nthetaStartupLatencyCpp_exact_mod_compiler` | `thetaTail_exact`, `nthetaTail_exact`, `dehash_interval_inverse`, `theta_leastTail_compiler`, `ntheta_leastTail_compiler` | holds over every input the compiler accepts (source, sum, window, another de-interleave, e.g. `qrs_feat&1/324` in [`examples.md#example-ecg`](examples.md#example-ecg)) |
| AGSE | `StartupBoundaries`: `agseTail_exact`, `agseOrigin_le_iff` | `agseTail_exact`, `agseOrigin_le_iff` | |
| Record window `MIN(e : N)` (origin `O_S + N - 1`, tail `W_S`) | `StartupBoundaries`: `recordWindowOrigin_le_iff`, `recordWindowTail_exact` | `recordWindowOrigin_le_iff`, `recordWindowTail_exact` | AGSE with `F = h = 1`; tested with multiple widths in one `SELECT` and nonzero input origin/tail |
| Common affine tail form `Φ`; equality with engine `PhaseStartupLatency` | `StartupBoundaries`: `affineTail_exact`, `phaseStartupLatency_eq_engine`, `affineOrigin_le_iff` | `affineTail_exact`, `affineTail_table`, `affineOrigin_le_iff` | |
| Whole-plan composition: exact origins and least admissible tails at every node | `PlanComposition`: `plan_defined_iff_origin`, `plan_rules_least`; operators in `PlanInstances` | `plan_defined_iff_origin`, `plan_rules_least` (eight-level plan covering every row of Table 1) | in Section 10 ("exact origins, least tails") |

<a id="paper-scope-sentence"></a>
## Scope alignment with Section 10 of the paper

Section 10 ("Scope of the machine evidence") of the paper matches the engine pin `c4e3eddf` of this package: Lean covers `Θ` and `~Θ` over every input the compiler accepts, and the compiler's interval rule for their output is confirmed by `ProofOracle.dehash_interval_inverse`, not by a formal proof. `Profs/VarTail.lean`, which the snapshot also holds, is not part of the evidence that section describes ([*`VAR` state*](#var-state)).
