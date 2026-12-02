# Roadmap of the paper

A guide to the paper that this artifact package accompanies. It describes what each section contains, how the paper is built, where the theorems, proofs and results are, and what is the contribution as opposed to context or comparison material. Section, definition, theorem, equation, table, figure and page numbers are those of the submitted English version, typeset at 10 pt as the DEBS 2027 call requires. **[after pin, #656]** That version comes from `retractordb` issue #656 and is not yet pinned here: the paper pin of [`MANIFEST.md`](../MANIFEST.md) §1 is still `artifact/651b`, typeset at 9 pt, whose pages differ and which still contains the paragraphs listed under [Moved out of the 10 pt paper](#moved-out-of-the-paper). Section, definition, theorem, equation, table and figure numbers are the same in both. Terms are explained in the [vocabulary](vocabulary.md); links at first use lead to its entries.

## Why this roadmap exists

A conference paper states its claims compactly and leaves the connections between them to the reader. This roadmap makes those connections explicit, so that the work can be understood, checked and reused without anyone having to explain it orally:

- **where each claim is** - the section, definition, theorem, table or figure that carries it;
- **what kind of evidence backs it** - a proof in the text, a machine-checked proof in Lean, agreement with an independent oracle, or a preregistered experiment with a scripted verdict - and therefore how strong the claim is;
- **what is context or comparison material** rather than contribution, and **what the paper does not claim**;
- **where the evidence lives** in this artifact package: the campaign map [`MAP.md`](../MAP.md), the pins [`MANIFEST.md`](../MANIFEST.md) and the reproduction guide [`REPRODUCE.md`](../REPRODUCE.md), whose §6 reruns the Lean checks.

The roadmap is secondary to the paper: where they differ, the paper is authoritative and the roadmap is to be corrected. It consists of four files:

| File | Content |
|---|---|
| [`readme.md`](readme.md) | this map: summary, contributions, section map, where the theorems and numbers are, what the paper claims and does not claim |
| [`lean.md`](lean.md) | the machine status of the proofs: what Lean checks, what is a definition or assumption of the model, what stays outside it |
| [`examples.md`](examples.md) | RQL examples for the theorems, with compiled plans and the values of the records |
| [`vocabulary.md`](vocabulary.md) | the terms, written also for a reader without mathematical training |

## Summary in a few sentences

RetractorDB is a continuous-query engine for edge devices. Every stream has a constant [rational interval](vocabulary.md#rational-number) between records, and the compiler turns an RQL program into a plan executed deterministically. The paper asks when the compiler may share [materialized](vocabulary.md#materialization) subplans of one program, and how this affects the writes to intermediate streams, the work performed and the [slot compute time](vocabulary.md#compute-time). Structural similarity is not enough, because a [shift](vocabulary.md#shift) of the inputs of an [interleave](vocabulary.md#interleave) can change the order of records at the same rate and origin. [R1](vocabulary.md#r1) rewrites the interleave when the input shifts span the same time. It preserves the indexed values and may shorten the [tail](vocabulary.md#startup-tail). [R2](vocabulary.md#r2) shares a computation when the [canonical keys](vocabulary.md#canonical-key) are equal and every output keeps its public schema. All compared properties follow from the plan itself, without cost estimates.

In a [preregistered](vocabulary.md#preregistration) campaign with eight equivalent monitors, the compiler alone finds sharing in three program families. The [logical materialization-write bytes](vocabulary.md#logical-byte) per public record fall by 50.0-58.3% against the [minimal ablation](vocabulary.md#ablation). The [median ratios](vocabulary.md#median-ratio) of slot compute time are 0.740-0.980, and the upper limits of their 95% [confidence intervals](vocabulary.md#confidence-interval) lie below the 1.05 bound. In an earlier campaign no cell met the 10% speedup criterion. This justifies the choice of write volume as the primary sharing metric, with a separate time bound.

## Thesis and three contributions, in order of importance

1. **Materialization sharing admitted by an equivalence guard** (the axis of the paper). R1 checks exact equality of the time spanned by the shifts around an interleave (`i·Δa = k·Δb`). R2 checks equality of canonical keys after ordering the operands of each stream sum in the fingerprint. Both tests rely on the plan. The passes themselves are not new techniques. The contribution is the use of the matched-shift identity in a guarded plan normalization that preserves public outputs. Campaign results are in Section 8, Table 3 and Figure 3.
2. **Plan-derived startup boundaries**. A static calculus of the [logical origin `O`](vocabulary.md#logical-origin) and the [startup tail `W`](vocabulary.md#startup-tail) for every studied operator kind. Every tail rule costs [`O(1)`](vocabulary.md#constant-time). Determining the origin may require a search of a nondecreasing [read map](vocabulary.md#read-map). The calculus agreed with an independent event-driven [oracle](vocabulary.md#oracle) on every observed node of 10,010 plans for each of two [seeds](vocabulary.md#seed). It is a result in its own right (it derives what PolyGraph leaves to the designer) and at the same time the validity condition of both campaigns. Section 5, Table 1.
3. **Plan size as a failed cost proxy** (a negative result, subordinate to contribution 1). In 13 cells and 780 runs no cell reaches the 10% improvement threshold, although normalization removes 1.6-30.0% of tokens and one to three nodes. Design implication: optimizer evaluation should measure materialization traffic or executed work, not plan size. Section 7, Table 2.

## How the paper is built

The order of sections follows the order of derivation, not the chronology of the work. First the problem and the model (1-3), then the formal definition of what a transformation must preserve and the theorem on R1 (4), then the calculus of startup boundaries, without which the equivalence relation would not be well defined (5). Method and preregistration (6) deliberately stand before both campaigns: the freezing of thresholds is described before any result. The plan-size campaign (7) precedes the sharing campaign (8), because it supplies its metric (materialization bytes, not time), the decisive class (`Q = 8`, from cell `W9_Q08`) and the reason time enters only as a price bound. Related work (9) defends the narrowed novelty through three boundaries, the limitations (10) set the scope of the claims, and the conclusion (11) gives one design lesson.

## Section map

| Section | Pp. | What it describes | Role |
|---|---|---|---|
| Abstract | 1 | The shift counterexample, the sharing condition, numbers from both campaigns | Entry point; all numbers return in Sections 7-8 |
| 1 Introduction | 1-2 | Edge context, the research question, the counterexample `(A>1)#(B>1)` versus `(A#B)>2` (Fig. 1), the notions of substrate, origin and tail, the model `(s_n, Δ)`, the dependency between the two campaigns, three contributions | **Important**: the paragraphs "The question" and "Contributions" are the shortest complete version of the thesis |
| 2.1 Architecture | 3 | Three programs: `xretractor`, `xqry`, `xtrdb`; artifacts (payload, schema descriptor, null/gap index) that let an external oracle check determinism after execution | Context |
| 2.2 Plan normalization with the guard | 3 | The R1 rate condition, R2 key equality (Fig. 2), the check of ordered public field names, five [profiles](vocabulary.md#profiles) (`STRUCT`, `ALGSTRUCT` and three auxiliary), logical materialization-write bytes per public record | **Core of the mechanism** and definition of the metric of Section 8 |
| 2.3 What the specification is relieved of | 3 | Specification study: RQL, Python and Flink agree with the oracle in 15 cells; the edit-site metric was uninformative | Supporting material, not a contribution |
| 3 ECG example | 3-4 | A Pan-Tompkins-style feature pipeline on MIT-BIH record 205, described in prose without a listing: the declarations, the window idiom of the 25-tap bandpass and the five stages; the program is in the documentation and its offload variant in the engine pin, with its text in [examples](examples.md#example-ecg) | Illustration on real data; the only place outside the generated corpus. Not a clinical detector |
| 4 Formal foundations | 4-5 | Def. 4.1, RQL operators, interleave formula (1), shift (2), Def. 4.2 (`Obs = Val ; Lat`, equations 3-5), **Theorem 4.3** with proof, the structural-similarity counterexample | **Formal core** |
| 5 Startup boundaries | 5-7 | The calculus of `O` and `W` (equation 8, Table 1 on p. 7), the interleave tail in phase form (9) and closed form (10), oracle verification, the status of this measurement (a retrospective confirmation) | **Contribution 2** and validity condition of the campaigns |
| 6 Method and preregistration | 6 | Freezing of metrics, thresholds and the decision script, Raspberry Pi 400 platform with PREEMPT_RT, probe, measurement discipline, disclosure of generative-AI use | Credibility of the results |
| 7 Plan-size campaign | 7-8 | Protocol (5 profiles, 7 families, 13 cells, 780 runs), Table 2, negative controls, secondary metrics in both directions, compile-time ratios, the W9 family as the materialization hypothesis | **Contribution 3** and justification of the metric of Section 8 |
| 8 Sharing campaign | 8-10 | [Families F9-R2, F9-R1, F9-X](vocabulary.md#f9-families), the `Q` grid, thresholds (40% of bytes, time ≤ 1.05), correctness gates, Table 3, Figure 3 (the reduction curve over `Q`), the work counter against Flink, check of the Flink ports, scope of the result with the trend controls, the identical-plan controls and one post hoc check | **Main result of the paper** |
| 9 Related work | 10-11 | Shared state (Noria, ISQM, GroupShare, FunShare, STREAM, Hamlet, DBSP...), three differences, synchronous languages, SDF/CSDF/PolyGraph, DSMS/TSDB, scope of the literature search | Defense of the narrowed novelty; the "three differences" block matters, the rest is background |
| 10 Limitations | 11-12 | Scope `Q = 8`, no standard benchmark, applicability of R1/R2 to existing programs (0 in the shipped examples), incompleteness of the guard, semantic boundaries, scope of the machine evidence, reproduction | **Important** for reading the strength of the claims correctly |
| 11 Conclusion | 12 | One design lesson and open questions | Closing summary |

## Theorems, definitions and proofs - where to look

- **Definition 4.1** (Section 4.1, p. 4). A stream is a [regular time series](vocabulary.md#stream) `((s_n)_{n ≥ O_S}, Δ)` with rational `Δ`. Its realization has the form `(S, O_S, W_S)`. Equation (1) defines the interleave through complementary inhomogeneous [Beatty sequences](vocabulary.md#beatty-sequences) at rational parameters, prior work cited in the paper (Beatty 1926, Fraenkel 1969; keys `beatty1926`, `fraenkel1969`); it is not a contribution of this paper. A shift by `m` from equation (2) gives origin `O_S+m` and tail `max(0, W_S-m)`.
- **Definition 4.2** (Section 4.2, p. 4): the most important definition of the paper. The [observation](vocabulary.md#observation) splits into a value part `Val` (interval, origin, schema, records with the null bitmap, gaps, materialization contract) and a latency part `Lat` (the tail in slots). A transformation is **[admissible](vocabulary.md#admissible-transformation)** (equation 5) when it preserves `Val` exactly and does not lengthen the tail of any public output. The relation is a [preorder](vocabulary.md#preorder), not an equivalence (footnote). This distinguishes the paper from GroupShare/FunShare, whose condition covers performance only.
- **Theorem 4.3** (Section 4.2, p. 5): the R1 transformation `φ(τ_i(A), τ_k(B)) → τ_{i+k}(φ(A,B))` with `i·Δa = k·Δb` preserves the interval, the origin and the indexed records, and the tail of the right side is no longer. In the RQL fragment without `VAR`, with schemas, gaps and materialization preserved, the transformation is admissible. The proof below the theorem derives the equality of values from the shift of the [progress maps](vocabulary.md#read-map) by `i` and `k` in equation (7), and the tail inequality from the comparison of terms `R'_n ≥ R_n - L`. It also shows a [strict instance](vocabulary.md#strict-inequality) with tails 2 and 0.
- **Machine status of the proof** - what Lean checks in Theorem 4.3 and in its transfer to public outputs: [separate file](lean.md#machine-status-thm-4-3).
- **The interleave tail and the other rules of Table 1** (Section 5, pp. 5-7) - the machine status of each rule: [separate file](lean.md#machine-status-table-1).
- **Counterexample** (end of Section 4, p. 5, and Figure 1). Replacing `φ(τ_1(A), τ_1(B))` with `τ_2(φ(A,B))` preserves rate and origin, but selects different source records in two slots of every period of three slots. For the data used in the paper the values of these records differ too. This is the main argument that [structural similarity](vocabulary.md#structural-similarity) is not enough for a rewrite.
- **[Non-locality of the interleave tail](vocabulary.md#non-locality)**: the 10 pt paper keeps the phase term in equation (10) and Table 1, but no longer has the paragraph that shows a local rule failing; see [Moved out of the 10 pt paper](#moved-out-of-the-paper).

## Numerical results - where to look

- **Table 3** and **Figure 3** (both p. 9): the main result. For `Q = 8`: byte reduction against the ablation 50.0% ([F9-R2, F9-R1](vocabulary.md#f9-families)) and 58.3% ([F9-X](vocabulary.md#f9-families)), against the natural Flink plan 87.5% and 84.4%; time ratios 0.917, 0.980, 0.740 with the upper limits of the intervals below 1.05. Figure 3 shows that the measured reduction curve over `Q` reproduces the frozen prediction.
- **Section 8, paragraph "Result"**: the [work counter](vocabulary.md#work-counter) falls by 87.5% against the natural Flink plan in all three families, so work falls together with write volume. The per-family counts of bytes, appends, work and substrates across `Q` are in the campaign record ([Moved out of the 10 pt paper](#moved-out-of-the-paper)).
- **Table 2** (p. 7): 13 cells of the plan-size campaign; closest to the threshold `W9_Q08` = 0.913, one regression `W3_d3` = 1.103.
- **Table 1** (p. 7): the rules of the startup calculus for every operator kind.

## What matters and what is only comparison material

**Core - the contribution rests on this:**
- Definition 4.2 and Theorem 4.3 with its proof, and the counterexample of Figure 1.
- The paragraph "The admissibility guard" in Section 2.2 (what exactly the canonical key compares) and the definition of the logical materialization-write byte.
- The calculus of Section 5 (Table 1, equations 9-10), its proof in the Lean model and the verification of the implementation by the oracle.
- Section 8: the result for the decisive class `Q = 8` against the **minimal ablation** - this is the key comparison.

**Justification of the method - important, but subordinate:**
- Section 7: the negative result that explains why the metric is the materialization byte and time only the price.
- Section 6: preregistration and measurement discipline, on which the credibility of the verdicts depends.
- The seven correctness [gates](vocabulary.md#gate) of Section 8, including `public_identity`. Each was run in three families before the metric was read, giving 21 `clean` results.

**Comparison material and context - not a contribution:**
- **[The natural Apache Flink plan](vocabulary.md#flink-plan)**: a reference on the plan side only (substrate and byte counts). It enters the 40% threshold, but RetractorDB and JVM times are not compared. Against it the metric is almost binary (`1 - 1/Q`), so it confirms sharing, not its effectiveness.
- **The manual Flink plan**: it reproduces the dumped `ALGSTRUCT` plan, so it is a ceiling rather than a blind test; no threshold rests on it.
- **[Post hoc analyses](vocabulary.md#post-hoc-analysis) and threshold-free checks in Section 8, "Scope of the result"**: without a threshold the paper reports the ratios for `Q = 1, 2`, that is trend controls planned in advance (R1 raises the median by 30-63%), a post hoc F9-R1 check at `Q = 1` comparing means and p99 (R1 moves work between slots without changing its total), and controls with identical plans (0.986 for F9-R1 - hence the effect of R1 on time is unresolved). All are observations, not tested hypotheses. The retrospective application of the 10% rule and the ordering of the ratios by the removed work left the 10 pt paper ([Moved out of the 10 pt paper](#moved-out-of-the-paper)).
- **Secondary metrics of Section 7** ([p99, p999](vocabulary.md#p99), [queue-emission latency](vocabulary.md#queue-emission-latency)) and the **failed plan-cost model** (one sentence in Section 10, "Semantic and implementation boundaries") - they show that there is no predictor; they do not replace the main verdict.
- **Section 2.3** (specification study) - the metric proved uninformative; no user study.
- **The ECG example (Section 3)** - shows the language on real data; not part of any campaign.
- **Section 9** outside the "three differences" block - literature background. The block itself matters: it grants priority for automatic sharing (Noria, ISQM) and for a preservation condition (GroupShare), and draws the novelty through three boundaries: the unit of sharing (a substrate with rate, origin and tail), who fixes identity and when (the compiler, one program, before execution, without estimates) and the preservation condition (exact `Val` and non-increasing `Lat`, derived from the plan).

**Earlier work, cited, not claimed as new:** Beatty sequences and Fraenkel's partition theorem as the basis of the interleave (prior work, cited in Sections 1 and 4.1 as `beatty1926`, `fraenkel1969`), the R1 and R2 passes themselves (Hirzel's catalog), determinism (synchronous languages), static rate analysis (SDF, CSDF, Lucy-n).

## Key terms

The definitions are in a separate [vocabulary](vocabulary.md), written also for a reader without mathematical training. The most important entries:

- stream and time: [slot](vocabulary.md#slot), [rational interval](vocabulary.md#rational-number), [logical origin `O`](vocabulary.md#logical-origin), [startup tail `W`](vocabulary.md#startup-tail);
- operators: [interleave `#`](vocabulary.md#interleave), [de-interleave](vocabulary.md#de-interleave), [shift `>`](vocabulary.md#shift), [stream sum `+`](vocabulary.md#stream-sum);
- the interleave tail: [phase form](vocabulary.md#phase-form), [closed form](vocabulary.md#closed-form), [non-locality](vocabulary.md#non-locality);
- equivalence: [`Val` and `Lat`](vocabulary.md#observation), [value equivalence](vocabulary.md#value-equivalence), [admissible transformation](vocabulary.md#admissible-transformation), [preorder](vocabulary.md#preorder);
- compiler: [substrate](vocabulary.md#substrate), [materialization](vocabulary.md#materialization), [R1](vocabulary.md#r1), [R2](vocabulary.md#r2), [canonical key](vocabulary.md#canonical-key), [guard](vocabulary.md#guard), [profiles](vocabulary.md#profiles);
- experiment: [minimal ablation](vocabulary.md#ablation), [decisive class `Q = 8`](vocabulary.md#q), [logical materialization-write byte](vocabulary.md#logical-byte), [work counter](vocabulary.md#work-counter), [preregistration](vocabulary.md#preregistration), [confidence interval](vocabulary.md#confidence-interval).

## Reading paths

- **5 minutes**: the abstract, the paragraphs "The question" and "Contributions" in Section 1, Figure 1, Table 3.
- **30 minutes**: in addition Section 2.2, Definition 4.2, Theorem 4.3 (without the proof), Table 1, Section 8 up to the paragraph "Result", Section 10.
- **Formal verification**: Section 4 in full with the proof, Section 5 with the derivation of equation (10), Section 10 "Scope of the machine evidence", then the [machine status of the proofs](lean.md), and then the proof mode of this package ([`REPRODUCE.md`](../REPRODUCE.md) §6).
- **Empirical verification**: Section 6, then Sections 7 and 8 with the gates; the protocols, raw tables and decision scripts are in `rdb-experiment` and in this package ([`MAP.md`](../MAP.md)), and Section 10 "Reproduction" describes reproduction without git and a compiler ([`REPRODUCE.md`](../REPRODUCE.md) §3).

## What the paper does not claim

- It does not claim that sharing always pays off - profitability was decided only for `Q = 8`; at `Q = 1, 2` R1 raises the median time.
- It does not compare the speed of RetractorDB and Flink, nor does it assess Flink's ability to share.
- It does not measure how often equivalent forms occur in real programs; in the 27 shipped examples sharing does not occur at all.
- It does not claim that the guard finds all equivalent subplans - it is deliberately incomplete (ISQM with SMT recognizes more, at the price of a solver and dependence on query order).
- It does not propose materialization bytes as a predictor of time (the same 50% reduction gives ratios 0.917 and 0.980).
- It gives no real-time guarantee - the reported maxima are empirical.
- The ECG pipeline is not a clinical detector.

## What the paper does claim and prove

The claims of the paper have different strengths. Below they are grouped by the kind of evidence, from the strongest.

**Proved mathematically and machine-checked (Lean 4 with Mathlib, over unbounded integers; files, theorems and engine tests are given in the [machine status of the proofs](lean.md)):**
- At the interleave node the R1 transformation `φ(τ_i(A), τ_k(B)) → τ_{i+k}(φ(A,B))` with `i·Δa = k·Δb` preserves the interval, the logical origin and every indexed record (Theorem 4.3, value part) [(R1 example)](examples.md#example-r1).
- The tail of the right side is no longer than the tail of the left side, and the inequality can be strict (tails 2 and 0 in the example from the proof), so R1 can shorten the startup delay (Theorem 4.3, latency part) [(R1 tail example)](examples.md#example-tail).
- The exact interleave tail has the phase form (9), equal to the closed form (10), computed in constant time (Section 5).
- The other rules of Table 1 are exact in the same availability model: the origin is exact and the tail least. The model covers `Θ` and `~Θ` over every input the compiler accepts (Section 10, "Scope of the machine evidence"; `retractordb` #651, included in the artifact pin `a11f1a1d`), with the compiler's interval rule confirmed by a test, not a proof ([machine status](lean.md#machine-status-table-1), [the paper's scope sentence](lean.md#paper-scope-sentence)).
- In a plan model built from the operators of Table 1 the rules give an exact origin and the least tail at every node, and R1 preserves interval, origin and records and does not lengthen the tail at every unchanged downstream node, public outputs included (paragraph after the proof of Theorem 4.3). This proof assumes that a record depends only on the records the node reads (the counterpart of the fragment without `VAR`) and takes the emission time `(n+1+W)·Δ` as a definition of the model; schema, gaps and the materialization contract are outside the model.

**Proved in the text, without machine checking:**
- In the RQL fragment without `VAR`, with public schemas, gaps and materialization preserved, R1 is an admissible transformation in the sense of Definition 4.2 on all public outputs. Values are preserved and no tail grows. The step from the node to the outputs rests on [induction over the DAG](vocabulary.md#graph-induction) and on the rules of Table 1 being [nondecreasing](vocabulary.md#nondecreasing) in the input tails. Lean also checks this step in the plan model (above); what remains without machine checking are the conditions on schemas, gaps and materialization, and the engine satisfying the record-locality assumption.
- Structural similarity is not enough for sharing. The counterexample `φ(τ_1(A), τ_1(B))` versus `τ_2(φ(A,B))` preserves rate and origin, but selects different source records in two slots of every period of three slots. Execution on distinguishable data shows the corresponding differences in values (Figure 1, end of Section 4). [Data and results of the example](examples.md#counterexample-r1).

**Stated in the text as properties of the construction, without a separate proof:**
- Equality of canonical keys implies value equivalence. The converse does not hold, so the guard is [deliberately incomplete](vocabulary.md#sound-incomplete) (Sections 2.2 and 10) [(R2 example)](examples.md#example-r2).
- The logical origin and the tail follow from the plan (the program and the intervals), so the admissibility decision does not depend on data, cardinality estimates or query submission order (Sections 1, 2.2 and 9).

**Confirmed empirically against an independent oracle (full agreement of the implementation, but not a proof about the C++ code):**
- Following Table 1, the compiler determines the exact origin and tail at every observed node, for all nine operator kinds, without overestimates or underestimates, on 10,010 plans for each of two seeds (Section 5). The rules themselves are proved in the model (above); the oracle checks that the implementation realizes them.

**Shown in a preregistered experiment (frozen thresholds and decision rule, verdict from the script):**
- At `Q = 8` the compiler alone finds sharing in all three families (F9-R2, F9-R1, F9-X), while the rule required two (Section 8).
- The logical materialization-write bytes per public record fall by 50.0-58.3% against the minimal ablation and by 84.4-87.5% against the natural Flink plan; both reductions exceed the 40% threshold (Table 3).
- The time price stays within the bound: the upper limits of the 95% intervals of the median ratio of slot compute time lie below 1.05 (ratios 0.917, 0.980, 0.740).
- Seven correctness gates in three families gave 21 `clean` results. In the finite campaign runs the public artifacts were identical between profiles with the same R1 state. Between R1 states the comparison required, among other things, an agreeing common prefix of at least 2,000 records and at least as many records with R1 on as with R1 off.
- Not only the write volume falls, but also the work performed: the work counter falls by 87.5% against the natural Flink plan in all three families (the falls against the ablation are in the campaign record, [below](#moved-out-of-the-paper)). The counter was fixed before measurement but is reported without a threshold, so it has no scripted verdict.
- In the seven studied families a smaller plan is not by itself evidence of slot headroom: in 13 cells and 780 runs normalization removes 1.6-30.0% of tokens and one to three nodes, and no cell reaches the 10% improvement threshold of the median slot compute time; the persistent materialization stays byte-identical (Section 7, Table 2).

**The design lesson the paper derives from this (Section 11):** optimizer evaluation should measure materialization write volume or repeated work directly instead of inferring a benefit from plan size, and algebraic sharing should target those costs.

<a id="moved-out-of-the-paper"></a>
## Moved out of the 10 pt paper

**[after pin, #656]** Setting the submission at 10 pt (`retractordb` #656) cost about two pages. To fit twelve, some paragraphs, the two RQL listings and panel (b) of Figure 3 left the submitted version. They remain in the 9 pt submission at the current paper pin `artifact/651b` and in the long version of the paper ([`MANIFEST.md`](../MANIFEST.md) §1), and the measurements behind them remain in the campaign record ([`MAP.md`](../MAP.md)):

| Content | 9 pt place | Where it remains in this package |
|---|---|---|
| The ECG program text | Section 3, listing | the documentation pin (usage example on MIT-BIH record 205); the offload variant `examples/ecg/rec205_h10/rec205-offload.rql` in the engine pin; its text, how to run it and the pinned values in [examples](examples.md#example-ecg) |
| Rate reduction by de-interleave (`qrs_feat&1/324`), traffic ratio 10.03x, startup loss `O+W = 23+36 = 59` | Section 3, "Rate reduction and the link budget" | the offload program above; the numbers in the 9 pt submission |
| [Non-locality of the interleave tail](vocabulary.md#non-locality): a local rule underestimates by `⌈(p+q-1)/p⌉ ≥ 1` slots, confirmed in 2,310 of 2,310 nodes | Section 5, "Why the interleave tail is not local" | `MAP.md`, hypothesis H10b (K24b, confirmed by K24d); the formula follows from equation (10) for `W_A = W_B = 0`, which Lean checks (`exactInterleaveTail_closed`, lower bound `exactInterleaveTail_declared_pos`), while the local rule itself is not formalized |
| The 360 Hz timing anchor (median 851.6 µs, maximum 44.1% of the slot) | Section 6, "Scale of the measured point" | `MAP.md`, the K18 anchors (R648 K18e on the engine pin); the single-threaded runtime without a rate ceiling stays in Section 10 |
| The post hoc linear cost model (258% error on held-out families) | Section 7, "No capacity prediction from plan features" | `MAP.md`, K6c; Section 10 keeps one sentence that the model failed |
| The F9-X program text | Section 8, listing | `MAP.md`, K26v3 (programs and preregistration in its campaign directory); Section 8 describes the forms in prose |
| Per-family counts of bytes, appends and substrates across `Q`; the work counter against the ablation (falls by factors 2, 5 and 4) | Section 8, "Underlying counts", "The work counter", "The shape of the effect across the grid" | `MAP.md`, K26v3; Section 8, "Result" keeps the 87.5% fall against Flink and the ceiling status of the manual Flink plan |
| Post hoc reading: the 10% rule applied retrospectively (F9-X improved, F9-R2 and F9-R1 neutral) and the ratios ordered by the removed costly work | Section 8, "Scope of the result" | the 9 pt submission and the long version; the numbers 0.740, 0.917 and 0.980 remain in Table 3 |
| Panel (b) of Figure 3: the time ratios and intervals at `Q = 8` | Figure 3 | Table 3, which shows the same ratios and intervals |
