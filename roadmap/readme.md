# Roadmap of the paper

This guide helps a reader or reviewer navigate the 12-page English conference paper, from the counterexample in Figure 1 to the sharing results in Table 3. Section, equation, theorem, table, figure and page numbers follow the compiled PDF of the paper. The engine pin of this package is `c4e3eddf` ([`MANIFEST.md`](../MANIFEST.md) §1).

## Why this roadmap exists

A conference paper states its claims compactly and leaves the connections between them to the reader. This roadmap makes those connections explicit, so that the work can be understood, checked and reused without anyone having to explain it orally:

- **where each claim is** - the section, definition, theorem, table or figure that carries it;
- **what kind of evidence backs it** - a proof in the text, a machine-checked proof in Lean, agreement with an independent oracle, or a preregistered experiment with a scripted verdict - and therefore how strong the claim is;
- **what is context or comparison material** rather than contribution, and **what the paper does not claim**;
- **where the evidence lives** in this artifact package.

The roadmap is secondary to the paper: where they differ, the paper is authoritative and the roadmap is to be corrected. It consists of four files:

| File | What it gives you |
|---|---|
| [`readme.md`](readme.md) | reading paths, core intuition, exact section map, evidence hierarchy, scope and non-claims |
| [`vocabulary.md`](vocabulary.md) | notation and naming tables (math, RQL, artifact), the glossary of the paper's terms, written also for a reader without mathematical training, and the general mathematical and statistical terms |
| [`examples.md`](examples.md) | runnable RQL examples with compiled plans (`xretractor -c`) and outputs, F9-X four-profile breakdown, ECG offload walkthrough, and per-section evidence links |
| [`lean.md`](lean.md) | machine status of the Lean 4 proofs: what is proved, what is a model definition or assumption, and what stays outside the model |

For campaign provenance, revision pins and reproduction commands, see [`MAP.md`](../MAP.md), [`MANIFEST.md`](../MANIFEST.md) and [`REPRODUCE.md`](../REPRODUCE.md) (§6 reruns the Lean checks).

## Reading paths

- **5 minutes:** Abstract, Section 1 ("The question" and "Contributions"), Figure 1, Table 3.
- **30 minutes:** add Section 2.2 (with Figure 2), Definition 4.2, Theorem 4.3 (without proof), Table 1, Section 8 up to "Result", and Section 10.
- **Formal verification:** Section 4 in full, Section 5 (derivation of eq. 10), Section 10 ("Scope of the machine evidence"), [`lean.md`](lean.md), and proof mode in [`REPRODUCE.md`](../REPRODUCE.md) §6.
- **Empirical verification:** Section 6, Sections 7-8 with the correctness gates, [`examples.md#examples-and-supporting-evidence`](examples.md#examples-and-supporting-evidence), [`MAP.md`](../MAP.md), and mirror-only reproduction without git or a compiler in [`REPRODUCE.md`](../REPRODUCE.md) §3.

## The core idea in one minute

RetractorDB is a deterministic continuous-query engine for edge devices. Every stream has a constant [rational interval](vocabulary.md#rational-number) `Δ` between records, fixing a logical slot grid before execution. The paper asks when the compiler may share [materialized](vocabulary.md#materialization) intermediate streams ([substrates](vocabulary.md#substrate)) within one RQL program, and what happens to write volume, executed work and [slot compute time](vocabulary.md#compute-time).

**Why structural similarity is not enough.** [Interleave `#`](vocabulary.md#interleave) merges two streams in proportion to their rates (with `Δa = 1/10`, `Δb = 1/5`, two records of `A` per record of `B`). Replacing `(A>1)#(B>1)` with `(A#B)>2` keeps the exact same rate and [logical origin](vocabulary.md#logical-origin) (`2`), yet alters two of every three records (Figure 1). Only when both input [shifts](vocabulary.md#shift) span the same time (`i·Δa = k·Δb`, e.g. `(A>2)#(B>1)` vs. `(A#B)>3`) are all indexed records preserved, and the rewrite can shorten the [startup tail](vocabulary.md#startup-tail) (Theorem 4.3).

**Two plan-only passes behind a static guard.** [R1](vocabulary.md#r1) factors matched input shifts out of an interleave when `i·Δa = k·Δb` in exact rational arithmetic. [R2](vocabulary.md#r2) canonicalizes the two children of each [stream sum `+`](vocabulary.md#stream-sum) and merges explicit `SELECT` computations whose [canonical keys](vocabulary.md#canonical-key) match (interval, input program, resolved field programs, output shapes). Around each pass the compiler compares the ordered field names of every public output. Origin `O` and tail `W` follow deterministically from the plan (Section 5), so admissibility needs no data sampling, cardinality estimates or submission-order assumptions.

**Why the primary metric is write volume, not plan size or speedup.** An earlier [preregistered](vocabulary.md#preregistration) campaign (Section 7) showed that removing 1.6-30.0% of tokens and 1-3 nodes failed to reach a 10% compute-time improvement in all 13 cells, while the only family with halved in-memory materialization (`W9`) gave the lowest time ratios. The sharing campaign (Section 8) therefore measures [logical materialization-write bytes](vocabulary.md#logical-byte) per public record as the primary metric and bounds the timing price at 1.05. With eight monitors split evenly across forms (`Q = 8`), the compiler alone cuts write bytes by 50.0-58.3% against each family's [minimal ablation](vocabulary.md#ablation) (84.4-87.5% against the natural Flink plan), with median slot-time ratios 0.740-0.980 and all upper 95% confidence limits below 1.05.

## How the paper is built and section map

Sections follow the order of derivation rather than chronology: problem and system (1-3) -> formal admissibility relation and R1 theorem (4) -> static calculus of `O` and `W` that makes admissibility decidable from the plan (5) -> preregistration and measurement discipline before any result (6) -> plan-size negative result justifying the metric, `Q = 8` and the 1.05 time bound (7) -> main sharing campaign (8) -> novelty boundaries in related work (9) -> limitations (10) -> one design lesson (11).

| Section (exact PDF title) | Pp. | Content | Role |
|---|---|---|---|
| Abstract | 1 | Shift counterexample, sharing condition, static calculus and oracle scope, numbers from both campaigns | Entry point |
| 1 Introduction | 1-2 | Edge context, single research question, counterexample `(A>1)#(B>1)` vs. `(A#B)>2` (Fig. 1), substrate/origin/tail, model `(s_n, Δ)`, link between the two campaigns, three contributions | **Core:** "The question" and "Contributions" state the complete thesis |
| 2 System (2.1 Architecture, 2.2 Guarded Plan Normalization) | 2-3 | Programs, deterministic artifacts, and the 15-case RQL/Python/Flink comparison with an inconclusive edit-site count (2.1). R1, R2, the guard (Fig. 2), five [profiles](vocabulary.md#profiles), and the logical materialization-write byte (2.2) | **2.2 defines the sharing mechanism and the metric of Section 8** |
| 3 Example: ECG Feature Pipeline | 3-4 | Five-stage Pan-Tompkins-style pipeline on MIT-BIH record 205 (`1/360` s, 25-tap low-pass FIR filter, differentiation, squaring, envelope, threshold) through `qrs_feat`. The offload variant with de-interleave is in [`examples.md#example-ecg`](examples.md#example-ecg) | Feature extraction on real data. W8 reuses the recording and repeats one monitor to test R1 (Section 7) |
| 4 Formal Foundations | 4-5 | Def. 4.1 (p. 4), RQL operators, interleave eq. (1), shift eq. (2), Def. 4.2 (`Obs = Val ; Lat`, eqs. 3-5, p. 4), **Theorem 4.3** with proof (eqs. 6-7, p. 5), Lean summary, structural-similarity counterexample | **Formal core** |
| 5 Plan-Derived Startup Boundaries | 5-6 (Table 1 on p. 6) | Static calculus of `O` and `W` (eq. 8, interval rules of `Σ`, `Θ`, `~Θ`, Table 1), interleave tail in phase form (9) and closed form (10), oracle check on 10,010 plans x 2 seeds, retrospective confirmation status | **Contribution 2** and validity condition of both campaigns |
| 6 Method and Preregistration | 6-7 | Frozen metrics/thresholds/decision scripts, Raspberry Pi 400 with `PREEMPT_RT`, probe, measurement discipline, generative-AI disclosure | Methodological credibility |
| 7 Plan Size Fails as a Cost Proxy | 7-8 | Protocol (5 profiles, 7 families, 13 cells, 780 runs), Table 2 (p. 7), negative controls, secondary metrics in both directions, compile-time ratios, `W9` materialization hypothesis | **Contribution 3** (negative result) and justification of Section 8 |
| 8 Equivalence-Guarded Materialization Sharing | 8-10 | [F9-R2, F9-R1, F9-X](vocabulary.md#f9-families), `Q` grid, calibration, thresholds (40% bytes, time <= 1.05), the earlier iteration with a complete matrix and no verdict ([`MAP.md`](../MAP.md), K26v2), 7 correctness gates (21 `clean`), Table 3 and Fig. 3 (p. 9), work counter vs. Flink, Flink plan checks, post hoc [uneven splits](#uneven-splits) at `Q = 8` (write and work counters, no timing or Flink runs), controls at `Q = 1, 2` and identical-plan controls | **Main result (Contribution 1)** |
| 9 Related Work | 10-11 | Shared state (Noria, ISQM, GroupShare, FunShare, STREAM, Hamlet, DBSP, `μ`Wheel, etc.), **three differences**, synchronous languages, SDF/CSDF/PolyGraph, DSMS/TSDB, literature-search scope | Defends narrowed novelty; the "three differences" block is key |
| 10 Limitations and Threats to Validity | 11-12 | Scope `Q = 8`, no standard benchmark, applicability (0 sharing in 27 shipped examples), guard incompleteness, semantic/implementation boundaries, scope of machine evidence, reproduction | **Essential** for gauging claim strength |
| 11 Conclusion | 12 | One design lesson (measure materialization/work directly, not plan size) and open questions | Closing takeaway |

## Contributions, theorems and key numbers

1. **Equivalence-guarded materialization sharing (Contribution 1, paper axis).**
   - *Mechanism:* Section 2.2 ("The admissibility guard", Figure 2) defines R1 (`i·Δa = k·Δb`) and R2 key equality (interval, canonicalized `FROM` tree, resolved field programs, output shapes) plus ordered public field-name checks. Neither pass is a new technique; the contribution is using the shift-matching value identity in a guarded, estimate-free plan normalization that preserves public streams.
   - *Formal basis:* **Definition 4.1** (p. 4) defines regular time series `((s_n)_{n ≥ O_S}, Δ)` and realizations `(S, O_S, W_S)` with interleave (eq. 1, via complementary inhomogeneous Beatty sequences at rational parameters, prior work of Beatty 1926 and Fraenkel 1969) and shift (eq. 2). **Definition 4.2** (p. 4) splits observation into `Val` (interval, origin, ordered schema, records + null bitmap, gaps, materialization contract) and `Lat` (startup tail in slots); an [admissible transformation](vocabulary.md#admissible-transformation) (eq. 5) preserves `Val` exactly and never lengthens `Lat` (a [preorder](vocabulary.md#preorder), not an equivalence). **Theorem 4.3** (p. 5) proves that R1 preserves interval, origin and indexed records and never lengthens the tail, with a strict instance (tails 2 and 0); in the RQL fragment without `VAR`, with schemas, gaps and materialization preserved, it is admissible. The counterexample at the end of Section 4 (Figure 1, symbolic records `a_k`, `b_k`; concrete numeric execution in [`examples.md#counterexample-r1`](examples.md#counterexample-r1)) shows why structural similarity alone fails.
   - *Empirical results (Section 8, Table 3 and Figure 3, p. 9):* for the preregistered even splits at `Q = 8`, byte reductions are **50.0%** (F9-R2, F9-R1) and **58.3%** (F9-X) against minimal ablation, and **87.5%** / **84.4%** against natural Flink (threshold: >= 40% against both). Median slot-time ratios against ablation are **0.917** [0.915, 0.927] (F9-R2), **0.980** [0.950, 0.993] (F9-R1) and **0.740** [0.721, 0.744] (F9-X), all upper 95% CI bounds below **1.05**. The [work counter](vocabulary.md#work-counter) falls by **87.5%** against natural Flink in all three families (and by factors of 2, 5 and 4 against minimal ablation; [`examples.md#sharing-counts`](examples.md#sharing-counts)). Figure 3 compares byte reduction with the slot-time ratio at `Q = 8`. At 50% reduction the ratios are 0.980 (F9-R1), 0.917 (F9-R2) and 0.778 (F9-X with R1 only, post hoc). The two open circles are descriptive comparisons outside the decision rule.

2. **Plan-derived startup boundaries (Contribution 2, validity basis of both campaigns).**
   - Section 5 (eqs. 8-10, Table 1 on p. 6) derives exact logical origin `O` and least startup tail `W` statically from the plan. Every tail rule costs `O(1)` (including the closed-form interleave tail, eq. 10); origins use `O(1)` formulas or search a nondecreasing read map `f_ι`.
   - An independent event-driven [oracle](vocabulary.md#oracle) matched the compiler on every observed node across 10,010 plans for each of two seeds in all nine operator kinds of the generated corpus (K24e); the `MIN(e : N)` record-window row was verified separately (K24f, [`MAP.md`](../MAP.md)). The calculus derives the logical origin and startup tail of indexed streams for the `Obs` comparisons in Sections 7-8. In PolyGraph the designer supplies startup phases and initial markings.
   - *Why the interval ratio matters.* In equation (10) the reduced ratio `Δa/Δb = p/q` fixes the interleave pattern. Even with both input tails at zero, [swapping the intervals](examples.md#example-tail) can change the output tail. The artifact calls this effect [non-locality](vocabulary.md#non-locality) and [quantifies the shortfall](examples.md#interleave-phase-evidence) of a rule using only the two input tails.

3. **Plan size as a failed cost proxy (Contribution 3, negative result subordinate to Contribution 1).**
   - Section 7 (Table 2, p. 7): across 5 profiles, 7 families, 13 timed cells and 780 runs, normalization removes 1.6-30.0% of compiled tokens (in the 11 non-control cells) and 1-3 plan nodes, yet **0/13** cells reach the 10% slot-time improvement threshold (12 neutral, 1 regression `W3_d3` = 1.103; closest `W9_Q08` = 0.913), while persistent materialization stays byte-identical. Compile-time ratios peak at 1.894 (W4), 1.370 and 1.328 across the full compile grid, with only one cell improving by > 10% (0.888).

## Reading the proof of Theorem 4.3

The proof (Section 4.2, p. 5) has three steps, each with a different kind of evidence.

- **Values at the interleave node.** Under the rate condition `i·Δa = k·Δb`, any `L = i+k` consecutive interleave records hold `i` records of `A` and `k` of `B`. The [progress maps](vocabulary.md#read-map) therefore shift by exactly `i` and `k` when the index moves back by `L` (equation 7), the same constituent is selected in every slot, and the left side yields record `c_{n-L}` of the right side. The origin threshold moves by `L` as well. Lean checks this step ([machine status](lean.md#machine-status-thm-4-3)).
- **Tail at the interleave node.** Each term `R'_n` of the interleave tail (equation 9) of the shifted inputs satisfies `R'_n ≥ R_n - L`, so the left side's tail is never shorter than `max(0, W - L)`, the tail of the right side. With `Δa = 1/10`, `Δb = 1/5`, `i = 2`, `k = 1` and zero input origins and tails, the tails are 2 and 0: a [strict instance](vocabulary.md#strict-inequality) ([R1 tail example](examples.md#example-tail)). Lean checks the inequality and the strict instance.
- **From the node to the public outputs.** In the fragment without `VAR`, [induction over the DAG](vocabulary.md#graph-induction) carries equality of indexed records through unchanged downstream nodes. The tail rules in Table 1 are [nondecreasing](vocabulary.md#nondecreasing) in the input tails, so no output tail grows. [Lean checks the argument](lean.md#machine-status-thm-4-3) in the plan model. The value proof assumes that a node's result depends only on the records it reads (`EvalLocal`). Whether the runtime satisfies that assumption is outside the proof.

<a id="public-output-conditions"></a>

**What remains outside the Lean model.** Definition 4.2 also requires the public schemas, gap sequences and [materialization contracts](vocabulary.md#materialization-contract) to stay unchanged.

- **Schemas (Section 2.2).** The compiler compares each public output's field names in order before and after each of the two passes. A separate inference pass (`inferFieldShapes` in `src/retractor/lib/compiler.cpp`) sets field types, lengths and array element counts after R1 and before R2.
- **Gaps (Section 4.2).** The runtime detects gaps only at declared sources. Every computed output affected by R1 therefore has an empty gap sequence in both plans.
- **Materialization (Section 2.2).** The rewrites retain the public nodes with their artifact identities, storage media and retention settings.

## Evidence strength by claim

| Evidence tier | What it establishes | Limits and pointers |
|---|---|---|
| **Machine-checked proof (Lean 4 + Mathlib, unbounded integers)** | At the interleave node: R1 preserves interval, origin and indexed records, never lengthens the tail, and has a strict instance (2 -> 0) (Thm. 4.3). Interleave tail phase form (9) is least and equals closed form (10). All other Table 1 rules are exact (including `Θ`/`~Θ` over every input the compiler accepts), and in a plan model built from Table 1 operators R1 propagates to unchanged downstream nodes including public outputs. | `emitTime = (n+1+W)·Δ` is a model definition; `EvalLocal` (no `VAR`) is an assumption; the compiler's interval rule for `Θ`/`~Θ` is tested, not proved; schemas, gaps, materialization, R2 and C++ code stay outside the model. Details: [`lean.md`](lean.md), [`REPRODUCE.md`](../REPRODUCE.md) §6. |
| **Paper proof (Section 4.2)** | In the `VAR`-free fragment, the plan result gives admissibility of R1 under Definition 4.2 when schemas, gaps and materialization are preserved. The [counterexample](examples.md#counterexample-r1) in Figure 1 shows why structural similarity alone fails. | The [public output conditions](#public-output-conditions) rely on the field-name check, type and shape inference, source-only gap detection and retention of the public nodes. |
| **Property of the construction (no separate proof)** | Equal canonical keys imply value equivalence (sound, [deliberately incomplete](vocabulary.md#sound-incomplete)); origin and tail follow from the plan, independent of data, cardinality estimates and submission order (Secs. 1, 2.2, 9, 10). | Missed sharing opportunities are not quantified. |
| **Independent event-driven oracle (implementation check, not C++ proof)** | Exact origin and tail at every observed node of 10,010 plans x 2 seeds across all nine generated operator kinds (K24e), plus record windows separately (K24f). | Retrospective confirmation at the repaired revision (Sec. 5); does not verify arbitrary C++ paths outside the tested matrix. |
| **Preregistered experiments (frozen thresholds & scripted verdict)** | At `Q = 8` with an even split (4+4 in F9-R2 and F9-R1, 2+2+2+2 in F9-X), 3/3 families pass (required >= 2) with 50.0-58.3% byte reduction vs. ablation, 84.4-87.5% vs. natural Flink, all 95% CI upper bounds <= 1.05, and 21/21 `clean` correctness gates (Sec. 8). In Sec. 7: 0/13 cells pass the 10% speedup rule (780 runs). | Work counter (87.5% vs. Flink; 2x/5x/4x vs. ablation) was pre-specified without a verdict threshold. |
| **Replication on a later engine revision (artifact only, not in the paper)** | The control replication R593 repeated both campaigns on a later engine revision (named in `MAP.md`), with confirmation criteria written into each directory's README before the measurement. With the same even splits at `Q = 8`, the replication confirmed 3/3 families. Byte reductions matched the predictions (1/2 for F9-R2 and F9-R1, 7/12 for F9-X) within the preregistered tolerance. Median slot-time ratios were 0.921 [0.918, 0.925] (F9-R2), 0.992 [0.990, 0.995] (F9-R1) and 0.751 [0.730, 0.753] (F9-X). Plan-size study: all 13 cells on one revision, the same classes (A = 0, B = 12, C = 1), the regression again in `W3_d3` (1.113). | It does not replace the numbers of the paper. The Flink side and `oracle_values` were not repeated. The frozen K6c analyzer flags the run `CAMPAIGN INVALID` because the current R1 also shortens the tail: R1 outputs are longer, with equal values on the common prefix, which Def. 4.2 admits. [`MAP.md`, R593 rows](../MAP.md) · [worked numbers](examples.md#replication-r593) |
| **Backward compatibility of later engine pins (artifact only)** | Each move of the engine pin after the campaigns, up to the current pin `c4e3eddf`, was checked against the previous pin on the corpus behind the paper's products, with no unaccepted divergence up to `806a2cce`. The move to `c4e3eddf` changes only the printed text of 107 of the 724 plan listings compared: `xretractor -c` now adds the length to the type of an array field. Stored values and verdicts are the same. | A check of the implementation, not a proof; the scope of each check is listed in [`MANIFEST.md` §2.1](../MANIFEST.md#21-code-for-reproduction-and-new-measurements). |
| **Design lesson (Sec. 11)** | Optimizer evaluation should measure materialization traffic or executed work directly instead of inferring benefit from plan size, and algebraic sharing should target those costs. | Neither reduction alone determines the change in slot compute time (50.0% byte reduction occurs at 0.778 post hoc and at 0.917 and 0.980 in the primary comparisons). |

## Context, comparison material and what the paper does not claim

**Supporting / comparison material (not claimed as contributions):**
- **Natural and manual Apache Flink plans (Sec. 8):** The natural plan uses one subplan per monitor. Plan dumps give the substrate counts. The 40% threshold uses counters from executed natural Flink jobs, with logical writes measured in canonical RetractorDB record bytes. The study excludes JVM timings. Against natural Flink, the predicted byte savings from full sharing are `1 - 1/Q` for F9-R1 and F9-R2 and `1 - 5/(4Q)` for F9-X (K26v3, `PREDECLARED_FLINK` in `verdict.py`). The metric is nearly binary at `Q = 8`. The manual Flink plan reproduces the dumped `ALGSTRUCT` plan and checks parity with that specific implementation of sharing. No threshold depends on it.
- **Timing controls (Sec. 8).** The planned trend checks at `Q = 1, 2` have no threshold. In F9-R1 at `Q = 1`, R1 redistributes three substrate writes per period from `(0, 1, 0, 2)` to `(1, 0, 1, 1)`. The busiest phase loses one write. A [post hoc analysis of the four phases](https://anonymous.4open.science/r/retractordb-experiment/results_20261116_issue623_step1/README.md) dropped the first 10% of slots per run. Across 20 blocks, medians were 133.4/133.3 µs for mean slot time and 207.5/251.8 µs for p99 (R1 on/off). At `Q = 8`, F9-R1 satisfies the 1.05 limit (upper bound 0.993). Its ratio of 0.980 is close to the 0.986 control, leaving the timing effect of R1 unresolved. See also the [retrospective application of the 10% rule](examples.md#retrospective-comparison).
- **What the identical-plan controls measure.** Each profile is a separately built binary (the `RDB_OPT_*` switches are build options; the four sharing-campaign binaries have four different SHA-256 values, [binary record](https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/ANEKS-2_worker_binaria.tsv)), so a control compares two binaries running the same plan. In the original campaigns the ratios were 1.019 and 1.006 in Section 7, and 1.004 and 0.986 in Section 8. The observed deviations of 0.4–1.9% from unity have no established cause and do not define a general noise threshold. In the R593 replication, with binaries rebuilt on a later revision, both plan-size controls include 1: `W5_Q32` 0.999 [0.996, 1.003] and `W7_Q32` 0.998 [0.994, 1.001] ([`examples.md#replication-r593`](examples.md#replication-r593)).
- **Secondary metrics (Sec. 7) and failed cost model (Sec. 10):** [p99, p999](vocabulary.md#p99), [queue-emission latency](vocabulary.md#queue-emission-latency), and the failed linear cost model (258.3% held-out error) explain why no compile-time predictor exists; none supersedes primary verdicts.
- **Specification study (Sec. 2.1) and ECG example (Sec. 3).** The study compares source constructs without a user study. The example uses the same ECG recording as W8. Repeating one monitor in W8 does not establish how often equivalent forms arise in practice.
- **Related work (Sec. 9):** the **"three differences"** block is central (it concedes automatic sharing to Noria/ISQM and performance-preservation bounds to GroupShare/FunShare, and narrows novelty to: (i) substrate unit with rate/origin/tail, (ii) compiler-derived identity in one program without estimates or submission-order dependence, (iii) exact `Val` + non-increasing `Lat` derived from the plan). Prior work not claimed as new: Beatty/Fraenkel interleave, R1/R2 pass categories (Hirzel), synchronous determinism, SDF/CSDF/Lucy-n static rate analysis.

**What the paper explicitly does NOT claim:**
- That sharing always pays off. The profitability test covers the preregistered even splits at `Q = 8`. At `Q = 1, 2`, R1 increases median slot time.
- Any runtime speed comparison with Apache Flink or assessment of Flink's sharing capabilities.
- How often equivalent forms occur in user code (0 sharing occurs in the 27 shipped RetractorDB examples).
- Completeness of the guard (it is deliberately incomplete; ISQM with SMT matches more at the cost of a solver and arrival-order dependence).
- That materialization bytes or work counts predict slot compute time.
- Hard real-time guarantees or a rate ceiling (reported maxima are empirical on a single-threaded runtime).
- That the ECG pipeline is a clinical QRS detector.

## Key terms

For a quick **symbol-to-RQL-to-artifact cheat-sheet** and full definitions, open [`vocabulary.md`](vocabulary.md):
- stream and time: [slot](vocabulary.md#slot), [rational interval](vocabulary.md#rational-number), [logical origin `O`](vocabulary.md#logical-origin), [startup tail `W`](vocabulary.md#startup-tail);
- operators: [interleave `#`](vocabulary.md#interleave), [de-interleave `&`, `%`](vocabulary.md#de-interleave), [shift `>`](vocabulary.md#shift), [stream sum `+`](vocabulary.md#stream-sum), [AGSE `@`](vocabulary.md#agse), [record window `MIN(e : N)`](vocabulary.md#record-window);
- interleave tail: [phase form](vocabulary.md#phase-form), [closed form](vocabulary.md#closed-form) (plus [non-locality](vocabulary.md#non-locality), a term of the artifact);
- equivalence: [`Val` and `Lat`](vocabulary.md#observation), [value equivalence](vocabulary.md#value-equivalence), [admissible transformation](vocabulary.md#admissible-transformation), [preorder](vocabulary.md#preorder);
- compiler: [substrate](vocabulary.md#substrate), [materialization](vocabulary.md#materialization), [R1](vocabulary.md#r1), [R2](vocabulary.md#r2), [canonical key](vocabulary.md#canonical-key), [guard](vocabulary.md#guard), [profiles](vocabulary.md#profiles);
- experiment: [minimal ablation](vocabulary.md#ablation), [decisive class `Q = 8`](vocabulary.md#q), [logical materialization-write byte](vocabulary.md#logical-byte), [work counter](vocabulary.md#work-counter), [preregistration](vocabulary.md#preregistration), [confidence interval](vocabulary.md#confidence-interval).

<a id="moved-out-of-the-paper"></a>
## Examples and supporting evidence

| Paper section | Worked examples and sources |
|---|---|
| 2-3 | [Specification counts](examples.md#sections-2-and-3-programs-and-specification-counts) and [ECG feature extraction](examples.md#example-ecg) |
| 4-5 | [Matched shifts and counterexample](examples.md#example-r1), [proofs and oracle checks](examples.md#sections-4-and-5-proofs-and-oracle-checks), and [interleave tail measurements](examples.md#interleave-phase-evidence) |
| 6-7 | [Measurement protocols, machine state and the plan-size study](examples.md#sections-6-and-7-protocols-measurements-and-the-plan-size-result) |
| 8 | [R2 with one monitor per form](examples.md#r2-write-counter), [F9-X program and four-profile breakdown](examples.md#section-8-sharing-programs-checks-and-results), [Flink pilot](examples.md#flink-pilot), [rate calibration](examples.md#measurement-rate-calibration), [correctness checks](examples.md#sharing-gates), [Table 3 worked calculation](examples.md#sharing-counts), [uneven splits at `Q = 8`](#uneven-splits), [required history in records](examples.md#history-capacity), [time ratios at every `Q`](examples.md#time-ratios-by-q) and the [R593 replication on a later engine revision](examples.md#replication-r593) |
| 9-10 | [Literature search, shipped examples and reproduction](examples.md#sections-9-and-10-literature-and-reproduction) |

<a id="uneven-splits"></a>
## Checking uneven splits at `Q = 8`

The [post hoc analysis](https://anonymous.4open.science/r/retractordb-experiment/results_20261218_H9_uneven/README.md) repeats each even split in Table 3 and tests two uneven splits per family. It measures writes and work without timing or Flink runs. For example, in F9-R2 at 7+1, R2 halves stream-sum merges (5,998 to 2,999) while saving zero bytes per public record. The preregistered verdict covers only the even splits.

The default run of [`bin/review.sh`](../bin/review.sh) and the `--remeasure` run both skip this analysis. To check the [nine results](https://anonymous.4open.science/r/retractordb-experiment/results_20261218_H9_uneven/summary.tsv), use a working copy of the experiment repository with its sibling campaign directories intact. In `results_20261218_H9_uneven`, run the following commands.

```bash
python3 gen_uneven.py --check
cp summary.tsv summary.original.tsv
python3 summarize.py
cmp summary.original.tsv summary.tsv
```

The [generator](https://anonymous.4open.science/r/retractordb-experiment/results_20261218_H9_uneven/gen_uneven.py) checks all nine programs and compares the three controls with the H9 programs. The [summary script](https://anonymous.4open.science/r/retractordb-experiment/results_20261218_H9_uneven/summarize.py) recomputes savings from the stored counters, checks the even splits against K26v3 and rewrites `summary.tsv`. A successful `cmp` prints nothing.

To collect fresh counters for all four profiles, run [`bash run_uneven.sh`](https://anonymous.4open.science/r/retractordb-experiment/results_20261218_H9_uneven/run_uneven.sh) before the summary step in a separate copy. The script replaces `cells/`. Set `BIN_REPO` to the root of the binary repository and `MANIFEST` to this package's [manifest](../MANIFEST.md).

For F9-X, compare the `add: scalenia` field on the `WORK` line in `cells/<profile>/<plan>/cell.counters` across profiles. The drop from 17,980 to 4,496 merges combines R1 and R2. With R1 already enabled, adding R2 reduces the count from 8,992 to 4,496.
