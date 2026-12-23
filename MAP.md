# CAMPAIGN MAP — what each one answers and whether it still holds

This file exists so that the fifty-nine `results_*` directories in
`rdb-experiment` can be read by someone who did not create them. The manifest
says **on what** the measurements were taken; the map says **what** was measured
and **whether the reading still holds**.

Status has three values:

* **current** — a result carried by the paper, or the project's present record;
* **superseded by X** — a result that was correct at its time, or diagnostic,
  whose role was taken over by a later run;
* **control** — a hygiene study or apparatus diagnostic; never a standalone
  result of the paper.

Each of the 59 `results_*` directories has its own row below. The classification
comes from `paper-arXiv/<paper>/research_plan.md` §3.6 and §14, and from
`rdb-experiment/JOURNAL.md`.

## Campaigns carrying the paper's present content

| Directory | Code name | The question it answers | Status |
|---|---|---|---|
| `results_20260818_K24e` | K24e / H10 — *plan-derived startup boundaries* | Is the static calculus of the logical origin and the startup tail exact in **the nine stream-operator classes the corpus reaches**? | **current, complemented by K24f** — nine exact classes out of nine, on both seeds; source of `tab:tail-exactness`. Not superseded: K24f narrows its claim to one further rule and leaves this measurement standing for its own engine state |
| `results_20260912_K24f` | K24f / H10 — *record-window logical origin* | Does the origin rule for a **record window in the `SELECT` list** (`O = O_src + W - 1`) agree with the event model, and do the nine K24e classes show no regression? | **current** — ten exact classes out of ten in both quantities, on both seeds (784 and 769 window nodes); the window's tail equals its producer's on every node. Adds the tenth class that K24e's corpus could not reach |
| `results_20260814_K26v3` | K26v3 / H9 — *equivalence-guarded materialization sharing* | Having allowed sharing only after a proof of subplan equivalence, does the compiler arrive at a common materialized subplan on its own — and does the reduction in **logical materialization write volume** come without a time penalty? | **current in the `Q=8` class**, 3/3 families; the primary measure is logical bytes of materialization writes per public record (50.0–58.3% against ablation, 84.4–87.5% against Flink's natural plan), with a time penalty below the 1.05 threshold; the warrant does not extend to peak resident state size or to general performance advantage; source of `tab:h9-primary`. English summary of the pre-registration (decisive class `Q=8`), the verdict and the file layout: `SUMMARY_EN.md` in that directory; the status lines at the top of its `README.md` and `PREDEKLARACJA.md` describe the moment of freezing, before the measurement, and stay unchanged because both files are in the frozen `manifest.sha256` |
| `results_20260801_K22v5` | K22v5 / H8 | What is the cost of specifying and modifying a query relative to procedural solutions? | **current** — descriptive result `C1=C3=C4=0`; the metric has a unit floor and is described as such; source of `tab:k22-constructs` |
| `results_20260730_K6c` | K6c | Where does the resource boundary of a multi-query plan lie? | **current** — boundary measured; the slot cost model failed (`MAE_test=258%`) and is described as such; source of `tab:k6-primary` |
| `results_20260728_K18` | K18 | Does repeating a recording produce bit-identical artifacts, and is interleave/de-interleave an identity? | **current** — 67 files with no difference beyond the 8-byte header field; 13 identity checks |
| `results_20260728_K19` | K19 | Do the `SUBTRACT` and AGSE phase formulas and their boundaries agree with the engine? | **current** — 468,220 + 2,239,488 phases; the capacity coverage gap was later measured in `results_20260728_extend` |
| `results_20260728_K4` | K4 | Which R1/R2 rule fires in the existing corpus, and how often? | **current** — five profiles, 400 results; the limitation of the non-reproducible path is stated explicitly |
| `results_20260728_extend` | extend | Did the AGSE capacity defect invalidate K18/K19/K4, and does the corrected revision preserve determinism? | **current as an audit** — no result was invalidated; the 360 Hz timing stage was repeated and exactness confirmed byte for byte |
| `results_20260726_G3` | K2 / G3 | Do the R1 oracle and the bridge to the engine agree over the full corpus? | **current** — 75,548 cases / 143,065,922 positions, plus a 13/13 bridge recorded before `fcc5a444`. From that commit the frozen `engine_check.py` reports 0/13 by design, also on the pinned engine; the corrected bridge is `results_20261002_G3b` (`7584a58`, the experiment pin since 2026-10-02), 13/13 on the pinned engine (retractordb #353) |
| `results_20261002_G3b` | G3b | Does the oracle-to-engine bridge of G3 still hold on the current engine once the expected tail of each form comes from the K24 event model? | **current** — corrected bridge of retractordb #353: 13/13 on the engine pin, while `fcc5a444^` fails it 0/13 on the tail alone; reuses `run_case` from the frozen G3 directory (`MANIFEST.md` §3) |
| `results_20260725` | SDF/CSDF axis | Do the four interleave representations share one trace, and what is their structural cost? | **current** — the basis of `tab:repr`; the later K2/G3 extends the bridge to the present semantics but does not replace the comparison of representations |

## Historical context still cited in the paper

These campaigns predate G1. The paper uses them solely as explicitly historical
context, never as evidence of the present performance boundary.

| Directory | Question | Status |
|---|---|---|
| `results_20260716` | The first rate/clients/FIR campaign: where do the execution and emission costs lie? | **current only as historical context** — superseded, for claims about the present revision, by K6c and K18 |
| `results_20260717` | How do the historical NumPy baselines and one Flink configuration compare? | **current only as historical context** — it establishes no ranking between systems |
| `results_20260718` | Are the artifacts deterministic and consistent across architectures? | **current only as a historical cross-architecture result**; present replay is checked by K18 |
| `results_20260719` | Do the 40 ms cost isolation and the subsequent rate/clients measurements localize the source of the tail? | **superseded, for present claims, by `results_20260721_bufferfix` and K18** |
| `results_20260721` | What is the rate threshold, and the influence of clients and FIR depth, before the buffer fix? | **superseded by `results_20260721_bufferfix`**, kept as a reference point |
| `results_20260722_thick_mesh` | Where, in a dense sweep, does the historical threshold between 480 and 510 Hz lie? | **current only as historical context** — it is not the present ceiling |

## Superseded campaigns — the historical record

| Directory | Code name | What it was | Status |
|---|---|---|---|
| `results_20260807_K24d` | K24d | H10 measurement on engine `34db1a2`: six exact classes out of nine | **superseded by K24e** |
| `results_20260807_K24p` | K24p | A repeat after an engine change, describing `db4a360` | **superseded by K24d** |
| `results_20260804_K24r` | K24r | Out-of-sample confirmation of part (a) | **superseded by K24d** |
| `results_20260804_K24b` | K24b | Closing of part (b), seed `20260805` | **superseded by K24d** |
| `results_20260803_K24` | K24 | The arc's first campaign; it exposed five engine defects | **superseded by K24p** |
| `results_20260810_K26v2` | K26v2 | An H9 iteration with no verdict: all 1,440 timing runs finished, then the decision procedure (`verdict.py`, `reduce_results.py`) failed. The paper quotes its time ratios at `Q = 8` (0.922 F9-R2, 0.989 F9-R1, 0.744 F9-X). `artifacts/K26v2/k26v2_p9/VERDICT.txt` prints the first and the third; the failed counter check withheld the second, which follows from `matrix/timing.tsv` in the same directory with `paired_bootstrap_ratio` of `results_20260814_K26v3/verdict.py`. The paper also says that F9-R1 and F9-X would fail without one repair: the negative control at `Q = 1` allows 0.005 where K26v2 required exact zero (`results_20260814_K26v3/PREDEKLARACJA.md` §7.3). From the root of the experiment repository, `python3 -I artifacts/K26v2/k26v2_p9/verdict_aneks4.py --matrix results_20260814_K26v3/matrix` applies the exact-zero rule to the K26v3 matrix and supports one family of three, where two are required; setting only `CONTROL_TOLERANCE` to 0 in the K26v3 `verdict.py` gives the same outcome. The residues, 1/10,104,760 in F9-R1 and 1/20,207,272 in F9-X, follow from `mechanism.tsv`: `DEFAULT` appends 4,496 public records at `Q = 1`, the ablation 4,494 | **superseded by K26v3**; not pooled with it |
| `results_20260809_K26` | K26 | An H9 iteration closed as `apparatus` | **superseded by K26v3** |
| `results_20260808_K23v2` | K23 iter. 2 | An H9 iteration; two families fell at the correctness gate | **superseded by K26v3** |
| `results_20260808_K23` | K23 iter. 1 | The first iteration of the H9 arc | **superseded by K23v2** |
| `results_20260801_K22v4` | K22 v4 | A halted iteration of the specification cost study | **superseded by K22v5** |
| `results_20260801_K22v3` | K22 v3 | A halted iteration of the specification cost study | **superseded by K22v4** |
| `results_20260801_K22v2` | K22 v2 | A halted iteration of the specification cost study | **superseded by K22v3** |
| `results_20260801_K22` | K22 v1 | A pilot and a record of apparatus development, with no H8 verdict | **superseded by K22v2** |
| `results_20260730_K6b` | K6 v2 | A cost campaign halted on a client defect and a wrong slot definition | **superseded by K6c** |
| `results_20260730_K6` | K6 v1 | The first pre-declaration of the cost campaign | **superseded by K6b** |
| `results_20260729_K5_rerun` | K5 | The repeated go/no-go point after the interval fix | **superseded as a structural result by K6c**, retains the GO verdict |
| `results_20260729_K5` | K5 iter. 1 | A semantic campaign halted after defect F9 was found | **superseded by `results_20260729_K5_rerun`** |
| `results_20260726_G1` | G1 / K1 | The observability probe that exposed the dependence of semantics on the plan and opened the G1 repairs | **superseded, for the present semantics, by K2/G3 and K18** |

## Controls and apparatus diagnostics

| Directory | What it is | Status |
|---|---|---|
| `results_20260731_instrument` | per-slot work probe, 43 cell-scales | **control** — K20 stage 1b, a singular layout, no verdict |
| `results_20260731_hygiene220` | hygiene of the E4 probe on `abe075e` | **control** — no effect; a precondition of stages 1b/1c |
| `results_20260731_hygiene217` | hygiene of the client fix on `1bb2d2c` | **control** — no effect; exposes a ratio bias |
| `results_20260731_hygiene` | hygiene of the client patch on `e1e5181` | **control** — no effect |
| `results_20260731_costmodel3` | third attempt at a slot cost model | **control** — the window-family feature adds nothing |
| `results_20260730_hygiene` | hygiene of the measurement probe | **control** — no effect |
| `results_20260729_hygiene` | hygiene of the interval fix and of apparatus determinism | **control** — no effect; it caught empty comparisons posing as success |
| `results_20260721_bufferfix` | a rate/clients/FIR repeat after `facctxtsrc` buffering was restored | **apparatus-repair control** — the source of the historical context, not the present ceiling |

## Campaigns after the paper's

None of these carries a claim of the paper on its own; `MANIFEST.md` §4.3 lists
their archives. The R593 rows are the control replication of retractordb #593 on
newer engine revisions; R618 re-checks the paper's products on the engine pin `16c516f9` against `e389edd3`, and R618 K18c is the 360 Hz anchor the paper text calls the
current revision. R631 re-checks them on the engine pin `758be53b` against `16c516f9`, and R631 K18d re-measures the 360 Hz anchor on that pin. R648 re-checks them on the engine pin `7e5659f4` against `758be53b`, and R648 K18e re-measures the 360 Hz anchor on that pin. R651 re-checks them on the engine pin `a11f1a1d` against `7e5659f4`; the anchor was not re-measured there, and R648 K18e carries over to that pin (`MANIFEST.md` §3). The move to the engine pin `1559413f` has no campaign of its own: it was checked against `a11f1a1d` as recorded in `MANIFEST.md` §2.1, and R648 K18e carries over to that pin as well. The same holds for the engine pin `0a465708`, which differs from `1559413f` only in a test script. The submitted paper text at the pins `artifact/656`, `artifact/656b`, `artifact/656c`, `artifact/659`, `artifact/677`, `artifact/677b`, `artifact/677c`, `artifact/678`, `artifact/666`, `artifact/666b`, `artifact/666c`, `artifact/666d`, `artifact/666e`, `artifact/666f` and `artifact/666g` no longer quotes the anchor; the full versions at that pin still cite R618 K18c. The other rows are engine-development measurements of
retractordb #376, #600, #603 and #607 on a use-case corpus that is not yet
published; their READMEs say so, and only checksum indexes of their raw data are
in the repository.

| Directory | Code name | The question it answers | Status |
|---|---|---|---|
| `results_20261103_R593_K6c` | R593 K6c | Does the K6c Tier B class distribution hold on engine `dfcc42d2`? | **control** — A=0, B=12, C=1 as in K6c; the frozen artifact-sum check flags the seven R1 cells, observable equality holds in 7 of 7 |
| `results_20261103_R593_H9` | R593 H9 | Do the three K26v3 families stay supported at Q=8 on engine `dfcc42d2`? | **control** — 3 of 3 supported, prices 0.921 / 0.992 / 0.751; the Flink comparison was not repeated |
| `results_20261104_R593_K18` | R593 K18 | Replay stability, round-trip exactness and the 360 Hz timing anchor on engine `dfcc42d2` | **superseded as the current-revision anchor by R593 K18b**; replay 67 files without difference, round-trip exact, E1 median 885.7 us |
| `results_20261104_R593_K22v5` | R593 K22v5 | Do the K22v5 oracle runs at zero tolerance pass on engine `dfcc42d2`? | **control, not confirmed** — 9 of 15 cells pass; the six failures are field alignment in a window join after `5f310515`, not arithmetic; K22v5 stays a result of `dd733e3` |
| `results_20261107_R593_K18b` | R593 K18b | Replay stability, round-trip exactness and the 360 Hz timing anchor on engine `e389edd3` | **superseded as the current-revision anchor by R618 K18c**; replay 67 files without difference, round-trip exact, E1 median 916.4 us |
| `results_20261111_R618` | R618 | Do the paper's products carry over from engine `e389edd3` to `16c516f9` (closed form of the interleave tail)? | **control** — confirmed: K24e and K24f byte for byte on both seeds, backward-compatibility check without unaccepted divergence in seven groups, 27 of 27 examples identical with the optimizer switches on and off |
| `results_20261111_R618_K18c` | R618 K18c | Replay stability, round-trip exactness and the 360 Hz timing anchor on the engine pin `16c516f9` | **current in the paper** — the anchor the pinned paper text calls the current revision; replay 67 files without difference, round-trip exact, 360 Hz with 19,999 intervals, E1 median 851.6 us, queue-emission max 1351.5 us (48.7% of the slot budget) |
| `results_20261121_R631` | R631 | Do the paper's products carry over from engine `16c516f9` to `758be53b` (Lean proofs of the plan composition, R1 guard for `VAR`, deinterleave interval validation)? | **control** — confirmed: K24e and K24f byte for byte on both seeds, backward-compatibility check without unaccepted divergence in seven groups (709 plans), 27 of 27 examples identical with the optimizer switches on and off, proof mode 86 of 86 |
| `results_20261122_R631_K18d` | R631 K18d | Replay stability, round-trip exactness and the 360 Hz timing anchor on the engine pin `758be53b` | **superseded as the engine-pin anchor by R648 K18e** — replay 67 files without difference, round-trip exact, 360 Hz with 19,999 intervals, E1 median 870.6 us, queue-emission max 1372.4 us (49.4% of the slot budget); not cited by the paper |
| `results_20261124_R648` | R648 | Do the paper's products carry over from engine `758be53b` to `7e5659f4` (layer A of the Lean proofs, arithmetic range corrections #635 to #647)? | **control** — confirmed: K24e and K24f byte for byte on both seeds, backward-compatibility check without unaccepted divergence in seven groups (712 plans), 27 of 27 examples identical with the optimizer switches on and off, proof mode 118 of 118 |
| `results_20261124_R648_K18e` | R648 K18e | Replay stability, round-trip exactness and the 360 Hz timing anchor on the engine pin `7e5659f4` | **current on the engine pin**, carried over without a new measurement to `a11f1a1d` (R651), to `1559413f`, to `0a465708`, to `806a2cce` and to `c4e3eddf` (`MANIFEST.md` §3) — replay 67 files without difference, round-trip exact, 360 Hz with 19,999 intervals, E1 median 864.4 us, queue-emission max 1363.7 us (49.1% of the slot budget); not yet cited by the paper |
| `results_20261128_R651` | R651 | Do the paper's products carry over from engine `7e5659f4` to `a11f1a1d` (Θ and ~Θ proved over every input the compiler accepts, Lean v4.36.0)? | **control** - confirmed: K24e and K24f byte for byte on both seeds, backward-compatibility check without unaccepted divergence in seven groups (715 plans), 27 of 27 examples identical with the optimizer switches on and off, proof mode 126 of 126 |
| `results_20261104_R376` | R376 | retractordb #376: slot delay when a client connects, before and after #283 | **control** — engine-development measurement on the unpublished use-case corpus |
| `results_20261107_R376b` | R376b | retractordb #376: repetition of one family of R376 | **control** — engine-development measurement on the unpublished use-case corpus |
| `results_20261104_R600` | R600 | retractordb #600: releasing an abandoned client queue off the slot thread | **control** — engine-development measurement on the unpublished use-case corpus |
| `results_20261105_R603` | R603 | retractordb #603: residual cost after #600 | **control** — engine-development measurement on the unpublished use-case corpus |
| `results_20261105_R603C` | R603C | retractordb #603: reply-queue pool instead of unmapping in the slot | **control** — engine-development measurement on the unpublished use-case corpus |
| `results_20261105_R603D` | R603D | retractordb #603: draining in portions | **control** — engine-development measurement on the unpublished use-case corpus |
| `results_20261106_R603E` | R603E | retractordb #603: portions aligned to the gap after the slot | **control** — engine-development measurement on the unpublished use-case corpus |
| `results_20261106_R603F` | R603F | retractordb #603: subscriber liveness probe | **control** — engine-development measurement on the unpublished use-case corpus |
| `results_20261106_R603G` | R603G | retractordb #603: liveness probe cost with long-lived subscribers | **control** — engine-development measurement on the unpublished use-case corpus |
| `results_20261107_R607` | R607 | retractordb #607: liveness probe spread over communication-thread turns | **control** — engine-development measurement on the unpublished use-case corpus |

The tree `current/` of `rdb-experiment` is not a campaign: it holds a copy in
the current RQL syntax of each of the 224 campaign plans that still use a
deprecated form, under the original's path, with an index of checksums and
migration evidence (`current/README.md`). The originals and the campaigns' frozen
checksum manifests are unchanged.

## Hypotheses — state

The `H*` numbers are hypothesis identifiers in the research plan and in campaign
directory names. **The paper text the reviewer sees does not use them** — since
2026-08-25 both hypotheses carrying present content appear there under names
describing the result. The table below gives both wordings, so that moving from
the paper to this package requires no guessing:

| Number | Name in the paper (EN) | Name in the paper (PL) | Anchor in the typeset text |
|---|---|---|---|
| **H9** | `equivalence-guarded materialization sharing` | współdzielenie materializacji warunkowane równoważnością | `tab:h9-primary`, section `sec:eval-sharing` |
| **H10** | `plan-derived startup boundaries` | granice startowe wyprowadzane z planu | `tab:tail-exactness`, section `sec:foundations` |

| Hypothesis | Statement | Verdict |
|---|---|---|
| **H8** | the cost of specification and modification is lower than in procedural solutions | **split**; a descriptive result — nowhere is "H8 refuted" stated (K22v5) |
| **H9** | materialization sharing, admitted only after a proof of subplan equivalence, reduces the **logical bytes of materialization writes per public record** without a time penalty | **supported in the `Q=8` class**, 3/3 families (K26v3, 2026-08-16) |
| **H10a** | the static calculus of the startup tail and the logical origin is exact | **supported**, ten classes out of ten (K24e nine classes, 2026-08-18; K24f adds the record-window class, 2026-09-12) |
| **H10b** | the calculus is **non-local** for `#` nodes with both components declared: the natural local rule underestimates, and the shortfall has the pre-declared closed form `ceil((p+q-1)/p)` | **supported**, 2310/2310 divergences of that form (K24b, confirmed by K24d) |

**H9 is not a claim about plan size**, and this row's earlier wording ("reduces
the plan") was misleading here. The primary measured quantity is the cumulative
canonical width of records appended to or overwritten in materialized substrates,
divided by the number of public records. That is a logical write volume, not a
peak resident state size. Plan size as a cost measure **failed** on its own — K6c
showed it (0/13 cells, tokens smaller by 1.6–30.0% with no improvement in slot cost).
Taken together the two campaigns therefore say that a node count does not
suffice, and that what must be measured is materialization traffic or work
performed. Corrected 2026-08-26.

**The coverage of the logical origin is not complete**, and the H10a row must not
be read as saying it is. "Ten exact classes out of ten" means: for the ten
operator classes the generator's corpus produces, at the intervals, widths and
depths it draws. Outside that corpus the logical origin is **unmeasured**, and
three gaps are known by name:

* the RQL **stream generator** (`cells[$] STREAM cell[24]`) appears in no H10
  corpus — `oracle/plan.py` has no such construct;
* **rule conditions** and the **ad-hoc recompilation path** are likewise absent,
  although both run the same expression evaluator;
* the shape **"a record window over a record window"** is deliberately excluded
  from the random corpus — a window node carries `RATIONAL` fields, which the
  content model would mis-size — and is pinned only by a hand-computed case. The
  origin rule composes correctly there (measured), but not in the campaign.

Until K24f this had a sharper form worth recording: the record-window rule stood
in the engine, and in the snapshot pinned as this package's default reproduction
engine, **without any campaign or gate having measured it** — the corpus emitted
only `SELECT *`, so `windowWidthOf()` had no window token to find. That specific
gap is closed; the general statement above is not. Added 2026-09-12.

**H10b was written the wrong way round relative to the hypothesis** — the row
asserted that the calculus was local, whereas what was measured was its
**absence**. In the plan H10 is named "the exact and **non-local** determinacy
boundary of a multi-rate plan", and the criterion for part (b) reads: supported
when the natural local rule **diverges** from the exact one in at least 5% of the
corpus and the divergence has the form `ceil((p+q-1)/p)` in 100% of cases
(`paper-arXiv/<paper>/research_plan.md`, criterion H10b). The figure 2310/2310
counts the nodes at which the local rule **underestimated**, not those at which
it sufficed; the paper carries the same point in the paragraph *"Why the
interleave tail is not local"*. The verdict is unchanged. Corrected 2026-08-25.

## Formal proofs

Not a campaign: the engine snapshot carries a Lean 4 formalization in
`retractordb/math_proofs/`, checked by proof mode (`REPRODUCE.md` §6). The
authoritative per-theorem record is `retractordb/test/proof_manifest.tsv`; every
theorem has exactly one row there, and `proof_drift` fails when one does not.
Each row has one of three statuses: **TEST** (a test in `ut_proofOracle` checks
the engine against it), **uncovered** (it is about the engine but has no test
yet) and **out of scope** (a helper lemma, or a form with no engine
counterpart).

| Lean file | Statement | TEST | uncovered | out of scope |
|---|---|---|---|---|
| `InterleaveCovering` | interleaving is a sequential covering | 1 | 0 | 12 |
| `BeattyModel`, `BeattyPartition` | Beatty partition of positions (via Rayleigh's theorem in Mathlib) | 2 | 0 | 7 |
| `Deinterleave` | deinterleaving satisfies Fraenkel's conditions | 6 | 0 | 4 |
| `ExactInvertibility` | exact invertibility over the rationals | 4 | 0 | 0 |
| `EventOrder` | event-order perturbation (a counterexample) | 2 | 0 | 0 |
| `SumCommutativity` | commutativity of stream sum | 3 | 0 | 0 |
| `ShiftMatching` | rate-matched shift (R1) | 5 | 0 | 6 |
| `CausalShift` | R1 extended to causal shift, logical origins and record availability | 13 | 0 | 0 |
| `InterleaveTailExact` | exactness of the interleave tail as an availability bound, and its closed form | 5 | 0 | 14 |
| `StartupBoundaries` | exactness of the startup boundaries of Table 1 for an affine read map: sum, difference, deinterleaving (Θ and ~Θ), AGSE window, projection; the interval relation of the deinterleaves derived from the compiler's interval rule | 24 | 0 | 10 |
| `PlanComposition` | composition of the boundaries in a plan: exact logical origins, least admissible tails, tails monotone in the source tails | 5 | 0 | 3 |
| `PlanInstances` | each row of Table 1 as a node of the plan model, with its tail and origin rules; Θ and ~Θ over every input the compiler accepts | 18 | 0 | 6 |
| `PlanValues` | composition of values: a rewrite that is R1-admissible at its frontier preserves records at every unchanged node downstream, public outputs included | 3 | 0 | 3 |
| `VarTail` | outside the paper: the plan model with `VAR` state read in the emission slot; the first record that can see a `SET` write, one state history per plan, and conditions under which an R1 rewrite keeps that history and the records | 16 | 0 | 11 |
| `CppArith` | the C++ arithmetic of `SOperations.hpp` as checked arithmetic: `int`, `int64`, `__int128` and `boost::rational<int>`, with `none` where C++ has undefined behaviour | 0 | 0 | 19 |
| `EngineRules` | the functions of `SOperations.hpp` (helpers, read maps, startup rules) rewritten over that arithmetic: under explicit range conditions each rewrite gives `some` and equals the model's definition, saturated to `INT64_MAX` where the code saturates | 35 | 0 | 32 |
| **total** | 269 theorems | **142** | **0** | **127** |

Coverage is 142 of the 142 theorems that concern the engine (100.0%), as printed
by `proof_drift` at the engine pin `c4e3eddf`. At `a11f1a1d`, `1559413f`, `0a465708` and `806a2cce`
it was 126 of 126; retractordb #693 adds the 27 theorems of `VarTail`, which the paper
does not use (`REPRODUCE.md` §6). At `7e5659f4` it was 118 of 118;
retractordb #651 adds 9 theorems, which carry the origin and tail rules of Θ and
~Θ from an input with the interval of an interleave to every input the compiler
accepts: `dehash_interval_inverse` and `theta_ratio_compiler` in
`StartupBoundaries` derive the interval relation of the deinterleaves from the
compiler's interval rule, `theta_leastTail_compiler`, `ntheta_leastTail_compiler`
and `dehash_ticks` in `PlanInstances` and `thetaStartupLatencyCpp_exact_compiler`,
`nthetaStartupLatencyCpp_exact_mod_compiler` and `dehash_hso` in `EngineRules`
use it, and `dehash_target_pos` is a helper lemma, out of scope. The eight about
the engine are tested by `ProofOracle.dehash_interval_inverse`,
`ProofOracle.theta_leastTail_compiler` and `ProofOracle.ntheta_leastTail_compiler`,
which compile RQL plans with Θ and ~Θ over a source and over a stream sum. That
the compiler applies its interval rule rests on these tests, not on a proof. At
`758be53b` it was 86 of 86; layer A of
retractordb #634 adds 82 theorems in two files: `CppArith`, 19 lemmas of the checked
arithmetic, all out of scope, and `EngineRules`, 32 about the engine, each with a
test `ProofOracle.<f>Cpp_table` in `ut_proofOracle`, and 31 helper lemmas, out of
scope. For `EngineRules` a TEST row says less than for the other files: the theorem
is about the Lean rewrite of a C++ function, not about the function, and the test
shows that the rewrite equals the code on a grid that includes `INT_MAX` and
`INT64_MAX`. The faithfulness of the rewrite to the C++ code rests on review and on
that test, not on a proof; `REPRODUCE.md` §6 lists the other limits of layer A.
At `16c516f9` it was 41 of 41; the
four files of the plan composition (retractordb #630) add 67 theorems: 45 about
the engine, each with a test in `ut_proofOracle`, and 22 helper lemmas of their
proofs, out of scope. The emission time of the plan model
is a definition checked against the engine, and the locality of evaluation
(`EvalLocal`) is an assumption, not a result; `REPRODUCE.md` §6 lists both and
what the model leaves out. At `e389edd3` it was 40 of 40; the
theorem added between `e389edd3` and `16c516f9` is `exactInterleaveTail_closed` (the closed form of the
interleave tail that the engine computes since retractordb #617 equals the
maximum over the phase period), with a test in `ut_proofOracle`, and five helper
lemmas of its proof, out of scope. At the pin `40c28dbe` it
was 22 of 38 (57.9%): sixteen theorems were uncovered because the logical origin
of interleaving, the tail and read of the shift operator and the sample index of
stream sum are computed inline in the compiler and in `dataModel`, with no
separable function to test against a table. The engine code did not change for
this: `ut_proofOracle` gained a test for each of the sixteen (`retractordb`
`1389cc52`) that compiles a plan from RQL and runs it through `dataModel`, then
compares origins, intervals, tails and record values with the model. Two
theorems were added to `InterleaveTailExact` later
(`exactInterleaveTail_declared_pos`, `causal_shift_matching_declared`), both
with a test.

The tests compare on a bounded grid, so a TEST row means "the engine agrees with
the proved model on that grid", not "the engine is proved". The exact-tail
theorems are the model-level counterpart of H10a, which K24e and K24f support
empirically; neither replaces the other.

## Literature review

Not a campaign: the literature review behind the paper's positioning has its own
record, [`LITERATURE_PROTOCOL.md`](LITERATURE_PROTOCOL.md). On the sharing axis
it applies a two-part test to H9 (the unit of sharing; who fixes its identity,
and when) and on the startup-transient axis a two-part test to H10 (whether the
logical origin and the startup tail are separated; whether they come statically
from the plan). Neither axis has a work that answers both parts as the paper
does; the startup-transient axis has one conceptual precedent, named in section
7.3 of that file.
