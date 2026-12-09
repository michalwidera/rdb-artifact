# Machine status of the proofs

A supplement to the [roadmap of the paper](readme.md). It describes what [Lean 4 with Mathlib](vocabulary.md#lean) checks in Theorem 4.3, in its transfer to public outputs and in the rules of Table 1, what is an assumption or a definition of the model, and what stays outside the model. Section, theorem, equation and table numbers come from the compiled PDF of the paper. Terms are explained in the [vocabulary](vocabulary.md).

**Revision.** The tables describe the engine pin of this package, `0a465708` ([`MANIFEST.md`](../MANIFEST.md) §1), which includes `retractordb` issue #651 (`992e6a7d`); `math_proofs/` is the same as at the earlier pins `1559413f` and `a11f1a1d`; proof mode ([`REPRODUCE.md`](../REPRODUCE.md) §6) checks every theorem named here. The per-theorem record of the pinned revision, with its counts, is the *Formal proofs* section of [`MAP.md`](../MAP.md).

<a id="machine-status-thm-4-3"></a>
## Machine status of Theorem 4.3

In the paper: the paragraph right after the proof of Theorem 4.3 and Section 10, "Scope of the machine evidence". The Lean files are in `retractordb/math_proofs/Profs/` (the plan composition since engine revision `758be53b`, layer A described below since `7e5659f4`, the de-interleaves over every input the compiler accepts since `a11f1a1d`). [Lean 4 with Mathlib](vocabulary.md#lean) computes over unbounded integers, and proof mode of this package reruns the checks. The "Engine" column gives the test `ProofOracle.<name>` in `retractordb` that compares the implementation with the model on a finite grid - a test, not a proof about the C++ code.

| Claim | Status | Lean (file: theorem) | Engine |
|---|---|---|---|
| At the interleave node R1 preserves the interval, the origin and the indexed records | proof | `ShiftMatching`: `shift_matching_values`; `CausalShift`: `causal_shift_matching` | `shift_matching_values`, `causal_shift_matching` |
| The tail of the right side is no longer; the inequality can be strict (tails 2 and 0) | proof | `ShiftMatching`: `shift_matching_tail`, `tail_can_be_strict` | `exact_tail_rewrite`, `tail_can_be_strict` |
| The tail (`Lat`) does not grow at any downstream node, public outputs included | proof in the plan model built from the operators of Table 1 | `PlanComposition`: `plan_tail_mono`; operators in `PlanInstances` | `plan_tail_mono` |
| The values (`Val`: interval, origin, records) are equal at every unchanged downstream node, public outputs included | proof in the plan model, under the assumption `EvalLocal` | `PlanValues`: `r1_plan_admissible` (from `plan_substitution` and `r1_frontier`) | `r1_plan_admissible` (a chain of the operators of Table 1) |
| Record `n` is produced at time `(n+1+W)·Δ` | **definition of the model** (`emitTime`), not a result | `PlanComposition` | `plan_emission_schedule` |
| A record depends only on the records the node reads (`EvalLocal`); the counterpart of the statement in Thm. 4.3 about the fragment without `VAR` | **assumption**, not a result; `VAR` and `DO SET` break it | `PlanValues` | - |
| Schema, gaps and the materialization contract; the R1 pass in the compiler (the proof compares two plans); R2; `VAR` and `DO SET`; ad hoc queries; plan reload; history eviction; late real-time slots; jitter of `DEVICE` sources | **outside the model** | - | - |

The composition theorems `r1_plan_admissible`, `plan_rules_least`, `plan_tail_mono` and `plan_defined_iff_origin` depend only on the axioms `propext`, `Classical.choice` and `Quot.sound`. Since pin `7e5659f4`, `render.sh` checks the same for every theorem of the `Profs.*` modules (`AxiomCheck.lean`, the line `AKSJOMATY: OK`).

<a id="machine-status-table-1"></a>
## Machine status of the rules of Table 1

**In short:** all origins and tails of Table 1 and their composition in a plan are proved in Lean for the model. At the pin `0a465708`, as at `1559413f` and `a11f1a1d`, the model covers `Θ` and `~Θ` over every input the compiler accepts (`retractordb` #651; at `7e5659f4` only over an input whose interval is that of an interleave); details in the de-interleave row below.

The theorems concern read maps of the affine form `(n·p + c)/q`. Tuple reductions have the same read map as projection and are covered by `projectionTail_exact`. The model computes over unbounded numbers.

**Layer A.** Since engine pin `7e5659f4`, layer A (`Profs/CppArith.lean`, `Profs/EngineRules.lean`) transcribes the functions of `SOperations.hpp` into Lean: read maps, tail rules, the AGSE origin and helper functions. The transcription keeps the order of operations and computes in checked `int`, `int64` and `__int128` arithmetic, in which overflow and division by zero give `none`. Each theorem states that, under explicit range conditions, the transcription gives a result equal to the definition of the model, saturating at `INT64_MAX` where the code saturates. The theorems are about the transcription, not about the C++ code. The faithfulness of the transcription to the C++ code is checked by review and by the tests `ProofOracle.<f>Cpp_table` on a grid including the points `INT_MAX` and `INT64_MAX`, so that the engine's read maps have the affine form still rests on a test, not on a proof. `std::gcd` is modelled as `Int.gcd`.

**The interval relation of the de-interleaves.** Linking the rules for `Θ` and `~Θ` to the maps `Div` and `Mod` requires the interval relation `s = t·o/(t+o)`. The code does not check it, but it establishes it: the compiler (`resolveStreamIntervals` in `compiler.cpp`) gives the result of a de-interleave the interval `t = s·o/(o-s)` and rejects the plan when `o ≤ s`, and the relation follows from this rule algebraically. The derivation is proved as `dehash_interval_inverse`. That the compiler applies this rule is confirmed by the test `ProofOracle.dehash_interval_inverse`, not by a proof.

**Machine arithmetic and the whole plan.** Machine arithmetic belongs to the implementation: the rules compute in `int64` and `__int128`, and the compiler rejects a plan whose tail, logical origin or history capacity falls outside the 32-bit range. The application of these rules across the whole plan (`computeStartupLatency()`, `computeLogicalOrigin()`, `processRows()`, outside layer A) is confirmed by the oracle and the `ProofOracle` tests, but not by a proof.

The proofs are in the same availability model: the tail is least from an arbitrary threshold and the origin is exact. The paper names the interleave tail explicitly (Section 5); it covers the other rows with the general statement of Section 10 on the exactness of the other rules of Table 1, without theorem names. The paper bases the agreement of the implementation with the rules on an independent oracle (10,010 plans per seed, full agreement for all nine operator kinds). The "Engine" column as above: the `ProofOracle` tests check the functions of `SOperations.hpp` and plans compiled from RQL against tables computed by the Lean definitions.

| Rule | Lean (file: theorem) | Engine | Notes |
|---|---|---|---|
| Interleave tail: the phase maximum ([phase form](vocabulary.md#phase-form), equation 9) is the least tail | `InterleaveTailExact`: `exactInterleaveTail_exact` | `exactInterleaveTail_exact` | in the paper (Section 5) |
| Interleave tail: the phase form (9) equals the [closed form](vocabulary.md#closed-form) (10) | `InterleaveTailExact`: `exactInterleaveTail_closed` | `exactInterleaveTail_closed` | in the paper (Section 5); for two declared sources the tail is at least 1: `exactInterleaveTail_declared_pos` |
| Interleave origin | `CausalShift`: `interleaveOrigin_le_iff` | `interleaveOrigin_le_iff` | the step of the proof of Thm. 4.3 on the origin threshold: `interleaveOrigin_shift` |
| Shift: reading record `n-m`, origin `O_S+m`, tail `max(0, W_S-m)` | `CausalShift`: `causalShift_read`, `causalShift_tail_exact`; `PlanInstances`: `shift_originRule` | `causalShift_read`, `causalShift_tail_exact`, `plan_defined_iff_origin` | |
| Projection | `StartupBoundaries`: `projectionTail_exact` | `projectionTail_exact` | |
| Stream sum | `StartupBoundaries`: `sumTail_exact`, `sumOrigin_le_iff` | `sumTail_exact`, `sumOrigin_le_iff` | |
| Difference `δ` | `StartupBoundaries`: `subtractTail_exact` | `subtractTail_exact` | |
| De-interleaves `Θ` and `~Θ` | `StartupBoundaries`: `thetaTail_exact`, `nthetaTail_exact`, `dehash_interval_inverse`, `theta_ratio_compiler`; `PlanInstances`: `theta_leastTail_compiler`, `ntheta_leastTail_compiler`; `EngineRules`: `thetaStartupLatencyCpp_exact_compiler`, `nthetaStartupLatencyCpp_exact_mod_compiler` | `thetaTail_exact`, `nthetaTail_exact`, `dehash_interval_inverse`, `theta_leastTail_compiler`, `ntheta_leastTail_compiler` | over every input the compiler accepts: a source, a sum, a window, another de-interleave, such as `qrs_feat&1/324` in the ECG offload variant (`examples/ecg/rec205_h10/rec205-offload.rql`, to which Section 3 refers); at the earlier pin `7e5659f4` only over an input with the interval of an interleave (`theta_ratio`) |
| AGSE | `StartupBoundaries`: `agseTail_exact`, `agseOrigin_le_iff` | `agseTail_exact`, `agseOrigin_le_iff` | |
| Record window `MIN(e : N)` (origin `O_S + N - 1`, tail `W_S`; row added 2026-11-21) | `StartupBoundaries`: `recordWindowOrigin_le_iff`, `recordWindowTail_exact` | with the same names | this is AGSE with `F = h = 1`; test: several window widths in one SELECT list, sources with nonzero origin and tail |
| Common tail form `Φ` of an affine map; equality with the engine's `PhaseStartupLatency` | `StartupBoundaries`: `affineTail_exact`, `phaseStartupLatency_eq_engine`, `affineOrigin_le_iff` | `affineTail_exact`, `affineTail_table`, `affineOrigin_le_iff` | |
| Composition of the rules in a plan: exact origins and least admissible tails of every node | `PlanComposition`: `plan_defined_iff_origin`, `plan_rules_least`; operators in `PlanInstances` | `plan_defined_iff_origin`, `plan_rules_least` (an eight-level plan with every row of Table 1) | in the paper (Section 10: "exact origins, least tails") |

<a id="paper-scope-sentence"></a>
## The paper's scope sentence and the pin

The engine pin `0a465708`, like `1559413f` and `a11f1a1d` before it, includes #651. The paper's sentence in Section 10, "Scope of the machine evidence", states the scope of the proof at that pin: the model covers `Θ` and `~Θ` over every input the compiler accepts, and the compiler's interval rule for their result is confirmed by a test (`ProofOracle.dehash_interval_inverse`), not by a proof. The sentence was revised with the paper pin `artifact/651` ([`MANIFEST.md`](../MANIFEST.md) §1, *Move of 2026-11-29*) and is unchanged at the paper pin `artifact/651b` (*Second move of 2026-11-29*) at the paper pin `artifact/656`, the 10 pt version (*Move of 2026-12-03*), at the paper pin `artifact/656b` (*Second move of 2026-12-03*), at the paper pin `artifact/656c` (*Move of 2026-12-04*), at the paper pin `artifact/659` (*Second move of 2026-12-05*), and at the current paper pin `artifact/677` (*Move of 2026-12-09*); the earlier paper pin `artifact/632` said "only over an interleave input", which was true at the engine pin `7e5659f4`. The numbers and results of the paper do not change: #651 changes neither the engine code nor the oracle tables.
