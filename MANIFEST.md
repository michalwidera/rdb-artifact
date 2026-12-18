# MANIFEST — the artifact package's pins

State: **2026-08-28**. Built as part of K9b
(`paper-arXiv/<paper>/done/plan-realizacji-K9b.md`; `<paper>` here and below is the paper's directory in the private paper repository). Every repository pin is a full,
forty-character SHA. A branch name is not a version identifier.

## 1. Repositories and the pinned default layout

The default reproduction and all **new** runs use a pinned snapshot of the
current HEAD. This is a separate axis from the historical campaign provenance of
§2.2: past measurements are not rewritten onto newer code.

| Repository | URL | Default snapshot SHA | Role | Reviewer mirror |
|---|---|---|---|---|
| `retractordb` | `https://github.com/michalwidera/retractordb.git` | `806a2cce24475acd0bb316af3b95b77cead90db0` | engine and fixed tooling | `retractordb-engine` |
| `rdb-experiment` | `https://github.com/michalwidera/rdb-experiment.git` | `a5c48f981c88f454325e5243179a5efd91239586` | campaigns and data | `retractordb-experiment` |
| `documentation-rdb` | `https://github.com/michalwidera/documentation-rdb.git` | `6f45f652353ac84406d36b2245f80d5cbd14bc26` | EN documentation (derived) | `documentation-rdb` |
| `rdb-binaries` | `https://github.com/michalwidera/rdb-binaries.git` | `c9c650b65182aa607b34b4c77cb84b3069e7a62c` | prebuilt engine bundles for `--remeasure` (§7) | `retractordb-binaries` |
| `paper-arXiv` | `https://github.com/michalwidera/paper-arXiv.git` | `6380b599073d92bef81e1c80ed181692b2dc1e76` — tag `artifact/666c` | paper and research plan — **optional, private until review** (D-6) | — not mirrored |

The `rdb-artifact` repository is the entry point, so it does not pin its own SHA
in the same commit. Its URL is
`https://github.com/michalwidera/rdb-artifact.git` and it has been **public
since 2026-08-23**. Its reviewer mirror `retractordb-artifact` has existed since
2026-08-26 and was re-pointed on 2026-09-02 to revision
`3c5e4357de0e2fec0377f465848fcb128a1dc86d`; the other four mirrors in the table
were re-pointed the same day to the pins then above. **Moves of 2026-09-13:**
the engine pin moved (§2.1) and so did both documentation pins, from `07c89ac`
and `5b57ebd`, to carry the documentation's own drift against the Lean proofs
(`doc_drift_scalar_functions` and `proof_drift` pass against them). The English
documentation pin then moved once more, to `4b0b7ae`, which only removes
`gen_anonymous_pdf.sh`: its patterns spelled the author's name inside regular
expressions, where word-boundary redaction cannot reach it, so the mirror showed
it. The script now lives in the private paper repository. The experiment pin
moved from `4ca09c5` to `4ba2880`, which only adds `results_20260912_K24f/` —
the campaign that §2.2, `MAP.md` and `REPRODUCE.md` already describe, and that
the old pin did not contain. It then moved once more, to `f5475d0`, which only
adds `.csv.gz` copies of the nineteen raw K24-series CSV files of 1.2 MB or
more: the mirror refuses to serve a text file of that size (HTTP 502) and cuts
the repository ZIP off before reaching them, while it serves compressed files
byte for byte (`REVIEW_MIRROR.md`). The `campaign/H10-K24f` row of §2.2 keeps
`4ba2880`, the revision the campaign was recorded at. All five mirrors were
re-pointed on 2026-09-13 to the pins as they then stood (experiment `f5475d0`),
the entry point to `427f72e`, and the acceptance trial was repeated against them:
`MIRROR_TRIAL.md`, *Third trial*. Later the same day the experiment pin moved
once more, to `d319e88`, which changes no campaign data: the artifact-hygiene
regression now counts tracked files only and records five closed exceptions in
R14, and the K26v3 manifest entry of `verdict.py` is re-pinned after a
message-only translation, with the frozen SHA kept beside it. The tags
`campaign/H10-K24f` were created in both repositories, where §2.2 had declared
them before they existed. Both mirrors that this move concerns were re-pointed
the same day, `retractordb-experiment` to `d319e88` and `retractordb-artifact`
to `c15b1b5`, and the acceptance trial was run against them: `MIRROR_TRIAL.md`,
*Fourth trial*.
**Move of 2026-10-02:** the experiment pin moved from `d319e88` to `7584a58`, which only adds `results_20261002_G3b/` (the corrected G3 bridge of retractordb #353, see the note in section 3) and its `JOURNAL.md` entry; no campaign data changes. The move was made with `bin/move_pin.sh` (`REVIEW_MIRROR.md`, *Moving a pin*), which verified a fresh pinned workspace with `verify_pins.sh snapshot` and `reproduce_analytic.sh`. The mirrors `retractordb-experiment` and `retractordb-artifact` were re-pointed the same day to this pin and to the entry-point commit that declares it (`88a8ba6`), and the acceptance trial on the delta passed: `MIRROR_TRIAL.md`, *Fifth trial*.
**Move of 2026-11-07:** the experiment pin moved from `7584a58` to `5cc7b0a`, which adds the campaigns run after the paper's (§4.3): the control replication R593 of retractordb #593 and the measurements R376, R376b, R600 and R603 to R607, with their `JOURNAL.md` entries, `config/campaign_rate_r593k18.csv`, a `.gitignore` exception for the six R593 K6c archives that are in git, the current-syntax copy `results_20260803_K24/evidence/sub_ratio3_all_null.current.rql`, and `verify_probe_binary` in `lib/common.sh` accepting `RDB_OPT_SIMPLIFY_EXPRESSIONS` in `--build-info`. No data of the paper's campaigns changes. The move was made with `bin/move_pin.sh`; the raw-archive inventory of `verify_pins.sh snapshot` was extended to the new archives at the same time (§4.3).
**Second move of 2026-11-07 (retractordb #593, step 8):** the engine pin moved from `40c28dbe` to `e389edd3` (§2.1), and the documentation pins moved from `ba875ba` and `4b0b7ae` to `f8c4bdc` and `aa9f9d4`, the heads that describe that engine (97 and 92 commits; `doc_drift_scalar_functions` and `proof_drift` pass against them). The experiment pin moved from `5cc7b0a` to `84fee50` (tag `campaign/R593b`), which adds two things and changes no data of the paper's campaigns. The first is the tree `current/`: 224 copies of the repository's `.rql` plans in the current RQL syntax, with `current/INDEX.tsv` (original and copy hashes, migration status) and `current/README.md`. The original plans, the frozen hash manifests and their gates stay as they are; the copies sit in a separate tree because the frozen gates of K23, K23v2, K26, K26v2, K26v3 and R593 H9 count the `.rql` files of their own directories. The second is `results_20261107_R593_K18b/`, the 360 Hz timing anchor re-measured on the new engine pin (§3). Each pin was moved with `bin/move_pin.sh`; for the final pins `reproduce_analytic.sh` regenerated all eight groups in a fresh pinned workspace, `fig:qrs` with the binaries of the engine pin. The re-pointing of the mirrors and the acceptance trial on the delta: `MIRROR_TRIAL.md`, *Sixth trial*.
**Move of 2026-11-11 (retractordb #618):** the engine pin moved from `e389edd3` to `16c516f9` (§2.1): the closed form of the interleave tail (retractordb #617) and corrected examples (retractordb #613). The English documentation pin moved from `aa9f9d4` to `00e5717`, the head that describes that engine (2 commits; `doc_drift_scalar_functions` and `proof_drift` pass against it). The experiment pin moved from `84fee50` to `6720ed2` (tag `campaign/R618`), which adds `results_20261111_R618/` (the paper's products re-checked on the new engine against `e389edd3`, §2.1) and `results_20261111_R618_K18c/` (the 360 Hz timing anchor re-measured on the new engine, §3), with their `JOURNAL.md` entries and `config/campaign_rate_r618k18c.csv`; no data of the paper's campaigns change. The bundles pin moved from `50f6c70` to `29e8620`, which adds the eight bundles of `16c516f9` beside those of `e389edd3` (§7). The engine, documentation and experiment pins were each moved with `bin/move_pin.sh`; for the final pins `reproduce_analytic.sh` regenerated all eight groups in a fresh pinned workspace, `fig:qrs` with the binaries of the engine pin, and `REMEASURE.tsv` was renewed with `bin/make_inputs.sh --remeasure`. The mirror `retractordb-binaries` was re-pointed to `29e8620` on 2026-11-11 and still serves the bundles of `e389edd3` byte for byte. The re-pointing of the other mirrors and the acceptance trial on the delta, which also ran `--remeasure` from the live mirrors on x86_64 and aarch64: `MIRROR_TRIAL.md`, *Tenth trial*.
**Move of 2026-11-19:** the experiment pin moved from `6720ed2` to `ff5a116`, which adds two things and changes no data of the paper's campaigns. The first is `results_20261116_issue623_step1/`, the diagnosis of retractordb #623 (§4.3), with its index of raw files; the second is `results_20260814_K26v3/SUMMARY_EN.md`, an English summary of the K26v3 pre-registration (decisive class `Q=8`), the H9 verdict and the file layout, placed outside the frozen `manifest.sha256` of that campaign so that its gate still passes. The move was made with `bin/move_pin.sh`; the raw-archive inventory of `verify_pins.sh snapshot` was extended to the #623 index at the same time (§4.3), `verify_pins.sh snapshot` and `bin/review.sh` passed in a fresh pinned workspace, and `INPUTS.tsv` and `REMEASURE.tsv` were renewed with `bin/make_inputs.sh`. The engine, documentation, bundles and paper pins do not change. The re-pointing of the mirrors and the acceptance trial on the delta: `MIRROR_TRIAL.md`, *Eleventh trial*.
**Move of 2026-11-22 (retractordb #632):** the engine pin moved from `16c516f9` to `758be53b` (§2.1), which adds the Lean proofs of the plan composition (retractordb #630 and #631: `math_proofs/Profs/StartupBoundaries.lean`, `PlanComposition.lean`, `PlanInstances.lean` and `PlanValues.lean`; `MAP.md`, *Formal proofs*) and moves the engine by 22 commits. The experiment pin moved from `ff5a116` to `b3ca436`, which adds `results_20261121_R631/` (the paper's products re-checked on the new engine against `16c516f9`, §2.1) and `results_20261122_R631_K18d/` (the 360 Hz timing anchor re-measured on the new engine, §3), with their `JOURNAL.md` entries and `config/campaign_rate_r631k18d.csv`; no data of the paper's campaigns change. The bundles pin moved from `29e8620` to `f019591`, which adds the eight bundles of `758be53b` beside the earlier ones (§7). The documentation pin stays at `00e5717`: `doc_drift_scalar_functions` and `proof_drift` pass against it on the new engine. The paper pin does not change; its text, which still describes `16c516f9`, moves in a later step. The engine and experiment pins were each moved with `bin/move_pin.sh`; for the final pins `reproduce_analytic.sh` regenerated all eight groups in a fresh pinned workspace, `bin/review.sh` passed on a simulated mirror of them, and `REMEASURE.tsv` was renewed with `bin/make_inputs.sh --remeasure`. The re-pointing of the mirrors and the acceptance trial on the delta: `MIRROR_TRIAL.md`, *Twelfth trial*.
**Move of 2026-11-24 (retractordb #649):** the engine pin moved from `758be53b` to `7e5659f4` (§2.1), which adds layer A of the Lean proofs of retractordb #634 (`math_proofs/Profs/CppArith.lean`, `Profs/EngineRules.lean` and `AxiomCheck.lean`: the functions of `src/include/SOperations.hpp` rewritten in Lean over checked C++ arithmetic, with tests that the rewrites equal the C++ code on a grid, and a check of the axioms of every theorem; `MAP.md`, *Formal proofs*) and moves the engine by 23 commits, among them the corrections of retractordb #635, #636, #637, #640, #644 and #647. The experiment pin moved from `b3ca436` to `0517298`, which adds `results_20261124_R648/` (the paper's products re-checked on the new engine against `758be53b`, §2.1) and `results_20261124_R648_K18e/` (the 360 Hz timing anchor re-measured on the new engine, §3), with their `JOURNAL.md` entries and `config/campaign_rate_r648k18e.csv`; no data of the paper's campaigns change. The bundles pin moved from `f019591` to `f00ddda`, which adds the eight bundles of `7e5659f4` beside the earlier ones (§7). The English documentation pin moved from `00e5717` to `e3e142b`, the head that describes this engine: the machine-arithmetic rewrites of layer A and the checked axioms, the slot horizon of retractordb #640 (`xqry --horizon`, `timing.horizon`) and the updated compile-time error messages (2 commits; `doc_drift_scalar_functions` and `proof_drift` pass against it on the new engine). The paper pin does not change. The engine and experiment pins were each moved with `bin/move_pin.sh`; for the final pins `reproduce_analytic.sh` regenerated all eight groups in a fresh pinned workspace, `bin/review.sh` passed on a simulated mirror of them, and `REMEASURE.tsv` was renewed with `bin/make_inputs.sh --remeasure`. The re-pointing of the mirrors and the acceptance trial on the delta: `MIRROR_TRIAL.md`, *Fourteenth trial*.
**Move of 2026-11-28 (retractordb #651):** the engine pin moved from `7e5659f4` to `a11f1a1d` (§2.1), which widens the Lean proofs of the de-interleave rules of Table 1 (retractordb #651): the origin and tail rules of Θ and ~Θ, proved at `7e5659f4` only over an input whose interval is that of an interleave, are now proved over every input the compiler accepts. The interval relation that these proofs need is derived from the compiler's interval rule for a de-interleave (`dehash_interval_inverse` in `math_proofs/Profs/StartupBoundaries.lean`); that the compiler applies this rule is confirmed by the test `ProofOracle.dehash_interval_inverse`, not by a proof (`MAP.md`, *Formal proofs*; `REPRODUCE.md` §6). The same move takes `math_proofs/` from Lean, Mathlib and Verso v4.33.0 to v4.36.0 and the files of `Profs/` to the Lean module system, with the statements of the theorems unchanged. The engine moves by 10 commits; in `src/` they change only a comment in `src/retractor/lib/executorsm.hpp` and the default initialization of the `Colors` fields in `src/rdb/xtrdbTypes.hpp`, which removes undefined behaviour in `xtrdb` without prompt colours (`noprompt`). The experiment pin moved from `0517298` to `65fbcf1`, which adds `results_20261128_R651/` (the paper's products re-checked on the new engine against `7e5659f4`, §2.1) with its `JOURNAL.md` entry; no data of the paper's campaigns change, and the 360 Hz timing anchor is carried over without a new measurement (§3). The bundles pin moved from `f00ddda` to `bc3b101`, which adds the eight bundles of `a11f1a1d` beside the earlier ones (§7). The English documentation pin moved from `e3e142b` to `e433a8d`, which states the scope of the de-interleave proofs as above (1 commit; `doc_drift_scalar_functions` and `proof_drift` pass against it on the new engine). The paper pin does not change. The engine, experiment and documentation pins were each moved with `bin/move_pin.sh`; for the final pins `reproduce_analytic.sh` regenerated all eight groups in a fresh pinned workspace, `bin/review.sh` passed on a simulated mirror of them, and `REMEASURE.tsv` was renewed with `bin/make_inputs.sh --remeasure`. The re-pointing of the mirrors and the acceptance trial on the delta: `MIRROR_TRIAL.md`, *Fifteenth trial*.
**Move of 2026-12-05 (retractordb #659):** the engine pin moved from `a11f1a1d` to `1559413f` (§2.1), the last commit of retractordb pull request #662, after #661; the merge commit `acaaec5d` on `master` has the same tree. The move brings the keyword `LOOP` of `DECLARE` (retractordb #659), which keeps a file source wrapping under `--until-eof`, and the abbreviations `INT`, `BFILE` and `TFILE` of `INTEGER`, `BINFILE` and `TEXTFILE`. The ECG example `examples/ecg/rec205_h10/rec205-offload.rql` uses both, and so does the ECG listing in Section 3 of the paper since paper revision `3c0c9a1` ([`roadmap/examples.md`](roadmap/examples.md#example-ecg)); the engine `a11f1a1d` rejects that listing with a syntax error at `INT`. The bundles pin moved from `bc3b101` to `ca2f453`, which adds the eight bundles of `1559413f` beside the earlier ones (§7). The experiment pin and the documentation pin do not change; `doc_drift_scalar_functions` passes against the documentation pin on the new engine. The engine pin was moved with `bin/move_pin.sh`: `bin/verify_pins.sh` matched every pin, `INPUTS.tsv` was regenerated unchanged and `bin/review.sh` passed on a simulated mirror of the new pins; `REMEASURE.tsv` was renewed with `bin/make_inputs.sh --remeasure`, which changes only the two pins, the rows of the eight bundles and the row of `rec205-offload.rql`. The re-pointing of the mirrors and the acceptance trial on the delta: `MIRROR_TRIAL.md`, *Twenty-first trial*.
**Move of 2026-12-06 (retractordb #664):** the engine pin moved from `1559413f` to `0a465708` (§2.1), the merge commit of retractordb pull request #663 on `master`, and the documentation pin moved from `e433a8d` to `514705d`. Between the two engine revisions only `test/doc_drift_scalar_functions.py` changes: the check of the documented scalar functions now also accepts the abbreviations that `src/include/rqlFunctions.hpp` declares in the field `.alias` (`int`, `float`, `real` and `str` for `to_integer`, `to_float`, `to_double` and `to_string`). The documentation pin `514705d` names them, and the check at `1559413f` reports them as functions the engine does not know, so the documentation pin could not move without the engine pin. No file of `src/`, `math_proofs/` or `examples/` changes. The documentation pin `514705d` describes the syntax that the ECG listing of the paper uses since `artifact/659`: the keyword `LOOP` of `DECLARE` and the abbreviations `INT`, `BFILE` and `TFILE` (`query-language-construction/declare-command.md`, `declare-command-read-options.md`, `select-command/field-expressions-and-scalar-functions.md`, the railroad diagram of `DECLARE`, `usage-examples/ecg-visualization-mit-bih.md` and `appendices/python-jupyter-api.md`). The bundles pin moved from `ca2f453` to `f55a730`, which adds the eight bundles of `0a465708` beside the earlier ones (§7): the engine revision is part of each bundle's name and of the identity `bin/review.sh --remeasure` checks, so an unchanged engine code still needs its own bundles. The experiment pin and the paper pin do not change. Both pins were moved with `bin/move_pin.sh`: `bin/verify_pins.sh` matched every pin, `INPUTS.tsv` was regenerated unchanged and `bin/review.sh` passed on a simulated mirror of the new pins; `REMEASURE.tsv` was renewed with `bin/make_inputs.sh --remeasure`, which changes only its pins of `retractordb` and `rdb-binaries` and the eight bundle rows (266 inputs and 14 expected COUNT lines, as before); its tracing run found every deterministic quantity identical to the stored result, and its trial on a simulated mirror with no git, compiler or cmake on `PATH` passed with 7 groups and 14 of 14 COUNT lines, the same lines as in the *Twenty-first trial*. The re-pointing of the mirrors and the acceptance trial on the delta: `MIRROR_TRIAL.md`, *Twenty-second trial*.
**Move of 2026-12-13 (retractordb #678, P0.1):** the engine pin moved from `0a465708` to `806a2cce` (§2.1), the merge commit of retractordb pull request #679 on `master`, and the bundles pin moved from `f55a730` to `c9c650b`, which adds the eight bundles of `806a2cce` beside the earlier ones (§7). The move brings the correction of the R2 sharing key: `shareEquivalentSelectComputations()` in `src/retractor/lib/compiler.cpp` no longer compares a text fingerprint of the `SELECT` computations but their canonical keys, token by token, so distinct floating-point literals, mixed operand types and crafted string literals no longer collide into one shared computation. All 84 plans of the H9 grid stay byte-identical to `0a465708`; one compile log changes in its R2 counter line, and the `plans` group of `bin/reproduce_remeasure.sh` admits exactly that line (§2.1). `INPUTS.tsv` did not change (83 inputs), and `REMEASURE.tsv` was renewed with `bin/make_inputs.sh --remeasure`. The documentation pin `514705d` stays: `doc_drift_scalar_functions` and `proof_drift` pass against it on the new engine pin (§2.1). The paper pin does not change in this move, so until it moves the pinned text (`artifact/677c`) still describes the text fingerprint of `0a465708`. The re-pointing of the mirrors and the acceptance trial on the delta, together with those of the experiment pin below, which also ran `--remeasure` from the live mirrors on x86_64 and aarch64: `MIRROR_TRIAL.md`, *Twenty-seventh trial*.
**Second move of 2026-12-13 (retractordb #678, P0.2):** the experiment pin moved from `65fbcf1d` to `e54f896`, which changes no data of the paper's campaigns. It adds a dated correction at the end of `results_20260814_K26v3/WERDYKT.md`, with a pointer under *Jakość pomiaru*, a corrected matrix line in `results_20260814_K26v3/SUMMARY_EN.md` and a `JOURNAL.md` entry: the verdict stated that the matrix had no single slot overrun, and the raw probes hold 184 compute times above the longest slot of their family and 264 above the shortest, in 7,198,560 slots, while the stop criterion STOP-8 holds in every run and the H9 verdict stands (`REPRODUCE.md` §3, *Single slot overruns in the K26v3 matrix*, and `bin/check_k26v3_slots.py`). Neither file is in the frozen `manifest.sha256` of the campaign, which still matches 438 of 438. The move also carries `974a089`, which adds `results_20261105_R603/microtest/pmu_probe.c`, the source of a test program that `microtest/wynik.md` of R603 refers to. The move was made with `bin/move_pin.sh`: `verify_pins.sh snapshot` and `bin/review.sh` passed in a fresh pinned workspace, and `INPUTS.tsv` and `REMEASURE.tsv` were renewed with `bin/make_inputs.sh`. The engine, documentation, bundles and paper pins do not change. The re-pointing of the mirrors and the acceptance trial on the delta, together with those of the engine pin `806a2cce`: `MIRROR_TRIAL.md`, *Twenty-seventh trial*.
**Move of 2026-12-18:** the experiment pin moved from `e54f896` to `a5c48f9`, which changes no data of the paper's campaigns. It adds `results_20261218_H9_uneven/` and its `JOURNAL.md` entry: a post hoc analysis outside the preregistration, answering an internal assessment of 2026-12-18 that the H9 campaign split the monitors evenly among the query forms and so did not show whether the byte reduction depends on the split. The H9 plans at Q=8 are generated with uneven splits (F9-R2 and F9-R1 6+2 and 7+1, F9-X 3+3+1+1 and 5+1+1+1) and run with the P6 cell of R593 in the four profiles of the pinned bundles of `806a2cce`, counters only and no timing; the even splits reproduce the Q=8 rows of `results_20260814_K26v3/matrix/mechanism.tsv` byte for byte. The reduction against minimal ablation depends on the split in F9-R2 (0.0% at 7+1) and F9-X (44.4% at 5+1+1+1), not in F9-R1 (50.0% at every split), and the stream-sum merges do not depend on it. Neither reproduction path reads the new directory. The move was made with `bin/move_pin.sh`: `verify_pins.sh snapshot` and `bin/review.sh` passed in a fresh pinned workspace, and `INPUTS.tsv` was renewed with only its pin changed (83 inputs, 34 expected COUNT lines). `REMEASURE.tsv` was renewed with `bin/make_inputs.sh --remeasure` in a fresh workspace of the new pins, also with only its pin changed: every deterministic quantity remeasured is identical to the stored result, and `bin/review.sh --remeasure` on a simulated mirror passed with 7 groups and 14 of 14 COUNT lines, the 266 inputs matching. The engine, documentation, bundles and paper pins do not change; the pinned paper text (`artifact/666c`) does not cite the analysis yet. The re-pointing of the mirrors and the acceptance trial on the delta: `MIRROR_TRIAL.md`, *Thirty-third trial*.

Automatic updates are disabled. Mirror identifiers are not randomized — the author chooses
them. The addresses, the pins and the result of the credential-free trial are
recorded in [`MIRROR_TRIAL.md`](MIRROR_TRIAL.md).

**The `paper-arXiv` pin points at an annotated tag, not at a branch head
(decision of 2026-08-23); first `artifact/K9b`, then `artifact/594`, `artifact/594b`, `artifact/618`, `artifact/632`, `artifact/651`, `artifact/651b`, `artifact/656`, `artifact/656b`, `artifact/656c`, `artifact/659`, `artifact/677`, `artifact/677b`, `artifact/677c`, `artifact/678`, `artifact/666` and `artifact/666b`, since 2026-12-17 `artifact/666c`.** The other repositories pin by
snapshot SHA, because their `HEAD` moves rarely and for reasons that concern the
package. The paper repository behaves differently: in the fourteen days before
that tag it received **57 commits**, of which 28 touched `<paper>/`, 19 touched
`usecases/`, and the paper proper (`arxiv/`, `figures/`) — **two**. Pinning to
`HEAD` would therefore answer the question "what is the repository's latest
commit", whereas it must answer "which revision of the paper do these numbers
belong to".

The pin moves at a milestone, not at an editorial fix. Next move:
`artifact/submission` in K17. This is the same pattern as the `campaign/*` tags
in §2.2, and for the same reason.

**Move of 2026-11-09 (retractordb #594):** the paper pin moved from `b23aaf33` (tag `artifact/K9b`) to `74016c3` under a new annotated tag `artifact/594` (decision of 2026-11-08: a new tag, not a re-tagged one). The paper text changed since `artifact/K9b`, among other things by the R593 K18b timing anchor of retractordb #593 step 8. `artifact/K9b` is not moved or deleted; it stays as the record of the pin the first seven trials ran against. The pinned text makes no claim about `--remeasure` (`REVIEW_MIRROR.md`, end of *Unauthenticated acceptance trial*).

**Second move of 2026-11-09 (retractordb #594):** after the *Eighth trial* the paper pin moved from `74016c3` (tag `artifact/594`) to `3cf8e19` under a new annotated tag `artifact/594b`. The paper now states both paths from the mirrors alone, the analytic one and `--remeasure`, and cites the bundles mirror `retractordb-binaries`; the claim rests on the *Eighth trial* of `MIRROR_TRIAL.md`. `artifact/594` is not moved or deleted; it stays as the record of the pin the *Eighth trial* ran against.

**Move of 2026-11-11 (retractordb #618):** with the engine move of the same date the paper pin moved from `3cf8e19` (tag `artifact/594b`) to `3cc9905` under a new annotated tag `artifact/618`. All five versions of the paper now describe the closed form of the interleave tail that the engine pin `16c516f9` computes, the sentence on the status of the measurement is gone, and the current-revision timing anchor is R618 K18c (§3). `artifact/594b` is not moved or deleted; it stays as the record of the pin the *Ninth trial* ran against.

**Move of 2026-11-22 (retractordb #632):** after the *Twelfth trial* the paper pin moved from `3cc9905` (tag `artifact/618`) to `3acd046` under a new annotated tag `artifact/632`. All five versions of the paper now state what the Lean proofs of the plan composition at the engine pin `758be53b` establish (`MAP.md`, *Formal proofs*): the exactness of every rule of Table 1, Θ and ~Θ only over an interleave input, and their composition in a plan, with an R1 rewrite preserving values and lengthening no tail at every unchanged node downstream, public outputs included. The text names the limits of `REPRODUCE.md` §6: the emission time is a definition of the model, `EvalLocal` an assumption, and what the model leaves out. The measurements the paper cites, the shipped-examples check at `16c516f9` and the timing anchor R618 K18c among them, do not change; R631 and R631 K18d re-check them on `758be53b` (§2.1, §3). `artifact/618` is not moved or deleted; it stays as the record of the pin the *Tenth* to *Twelfth trial* ran against.

**Move of 2026-11-29 (retractordb #651):** after the *Fifteenth trial* the paper pin moved from `3acd046` (tag `artifact/632`) to `cac2faf` under a new annotated tag `artifact/651`. All five versions of the paper now state the scope of the Lean proofs of Θ and ~Θ at the engine pin `a11f1a1d` (*Move of 2026-11-28* above; `MAP.md`, *Formal proofs*): over every input the compiler accepts, with the compiler's interval rule for a de-interleave confirmed by the test `ProofOracle.dehash_interval_inverse`, not by a proof; the property Θ(A#B) = A still needs an interleave input. Only that sentence changes, in Section 10 of the submitted version, its Polish version and the 10 pt variant, and in the paragraph on the startup calculus of the two full versions; section, theorem, equation, table, figure and page numbers of the submitted 9 pt version are those of `artifact/632`. The measurements the paper cites, the timing anchor R618 K18c among them, do not change (§3). `artifact/632` is not moved or deleted; it stays as the record of the pin the *Thirteenth* to *Fifteenth trial* ran against.

**Second move of 2026-11-29:** after the *Sixteenth trial* the paper pin moved from `cac2faf` (tag `artifact/651`) to `d3b5073` under a new annotated tag `artifact/651b`. The submitted 9 pt version and its Polish version are reworded for length in the introduction, Sections 2, 6-8 and 10 and the conclusion, to recover page reserve: the body still ends on page 12, and References now start at the top of the right column of page 12. Section, definition, theorem, equation, table and figure numbers are those of `artifact/651` (all 40 labels of the 9 pt build agree), and so are the sentence on the scope of Θ and ~Θ in Section 10, the paragraph names this package cites and `references.bib`, so the five mirror addresses do not change. Every number of `artifact/651` still occurs in the text. Page numbers move: Figure 2 from page 3 to 2, equation (7) from 5 to 4, Section 8 from 8 to 7 and Table 3 from 9 to 8 (`roadmap/readme.md`). The measurements the paper cites, the timing anchor R618 K18c among them, do not change (§3). The two full versions and the 10 pt variant are not reworded and stay as at `artifact/651`; the 10 pt variant is frozen (author's decision of 2026-11-29: the submission stays at 9 pt) and is not a submitted version. `artifact/651` is not moved or deleted; it stays as the record of the pin the *Sixteenth trial* ran against.
**Move of 2026-12-03 (retractordb #656):** after the *Seventeenth trial* the paper pin moved from `d3b5073` (tag `artifact/651b`) to `17eadec` under a new annotated tag `artifact/656`. The organizers of DEBS 2027 confirmed on 2026-12-02 that the call's "font size set to 10 pt" applies, so the submitted version and its Polish version are now set with the `10pt` option of `sigconf` and compressed until the body again ends on page 12 (References at 11.83 pages, 14 pages in all); the 9 pt version of `d248b86` is frozen in `<paper>/variant9pt/` as the record of the state before compression. Section, definition, theorem, equation, table and figure numbers are those of `artifact/651b` (all 32 labels agree); page numbers move, as `roadmap/readme.md` gives them. Figure 3 keeps only its panel (a); panel (b) repeated the ratios and intervals of Table 3. Five paragraphs whose names this package cited leave the submitted text: *Scale of the measured point*, *Why the interleave tail is not local*, *Underlying counts*, *The work counter* and *The shape of the effect across the grid*; their content stays in the two full versions or in this package, and `roadmap/readme.md`, *Examples and supporting evidence*, says where. With *Scale of the measured point* the submitted text no longer quotes the 360 Hz timing anchor (§3). The same revision carries the wording corrections of retractordb #657 (the oracle scope of K24e and K24f, the R2 key, the units of the work counter, the W9 sentence) and the de-duplication of retractordb #658, in the submitted version, its Polish version and, where they repeat a corrected claim, the two full versions. The sentence on the scope of Θ and ~Θ in Section 10 and `references.bib` do not change, so the five mirror addresses do not change. No measurement the paper cites changes. `artifact/651b` is not moved or deleted; it stays as the record of the pin the *Seventeenth trial* ran against.

**Second move of 2026-12-03:** after the *Eighteenth trial* the paper pin moved from `17eadec` (tag `artifact/656`) to `c4f0186` under a new annotated tag `artifact/656b`, so that the pin names the text meant for submission. After `artifact/656` the submitted version and its Polish version were reworded in Section 9 (the third difference in paragraph (a) of the related work) and in Section 10 (the platform and generated-programs sentences, the reason for Q = 8, *Specification evidence*), with the same claims; one change narrows a claim: the campaign shows that the compiler can find such sharing, not that it finds it. The body now ends at 11.80 pages, 14 pages in all. Section, definition, theorem, equation, table and figure numbers, page numbers, the paragraph names this package cites and `references.bib` are those of `artifact/656`, so `roadmap/readme.md` and the five mirror addresses do not change. No measurement the paper cites changes. `artifact/656` is not moved or deleted; it stays as the record of the pin the *Eighteenth trial* ran against.

**Move of 2026-12-04:** after the *Nineteenth trial* the paper pin moved from `c4f0186` (tag `artifact/656b`) to `ddae99f` under a new annotated tag `artifact/656c`, so that the pin names the text meant for submission. After `artifact/656b` the submitted version was shortened in wording for the camera-ready page budget in Sections 1, 2, 3, 4 and 7, with the same claims, and two sentences changed what they say: Section 6 (*Platform*) states which engine revision each workload family of the plan-size campaign ran on instead of the history of two repairs, and Section 9 says that this manifest links to the literature-search protocol rather than listing it. The Polish version follows both. The submission's bibliography is now `references-anonimized.bib` (the former `references.bib`, with the same entries and the same five mirror addresses); `references-camera-ready.bib` serves only the non-anonymous camera-ready build. The body still ends at 11.80 pages, 14 pages in all. Section, definition, theorem, equation, table and figure numbers, page numbers and the paragraph names this package cites are those of `artifact/656b`, so `roadmap/readme.md` does not change. No measurement the paper cites changes. The paper pin is exact in this direction only: the camera-ready bibliography cites this package by DOI or by a revision before this move, never by the revision that pins the paper (decision of 2026-12-04). `artifact/656b` is not moved or deleted; it stays as the record of the pin the *Nineteenth trial* ran against.

**Second move of 2026-12-05 (retractordb #659):** after the *Twentieth trial* the paper pin moved from `ddae99f` (tag `artifact/656c`) to `3c0c9a1` under a new annotated tag `artifact/659`, together with the engine move of the same date (*Move of 2026-12-05* above). The ECG listing of Section 3 now uses the abbreviations `INT`, `BFILE` and `TFILE` and declares both coefficient files with `LOOP`, as `examples/ecg/rec205_h10/rec205-offload.rql` does at the engine pin `1559413f`, and one sentence after the listing says that `LOOP` rereads the one-record coefficient files until the signal ends; the engine `a11f1a1d` rejects that listing (§2.1). The Polish version and the two full versions follow. The paper's source records that every column of pages 3 to 12 ends as at `artifact/656c` and that References start at the same height of page 12, so section, theorem, equation, table, figure and page numbers and the paragraph names this package cites are those of `artifact/656c`, and `roadmap/readme.md` does not change. No measurement the paper cites changes. `artifact/656c` is not moved or deleted; it stays as the record of the pin the *Twentieth trial* ran against.

**Move of 2026-12-09 (retractordb #666, #677):** the paper pin moved from `3c0c9a1` (tag `artifact/659`) to `4c06db2` under a new annotated tag `artifact/677`, so that the pin names the text meant for submission. After `artifact/659` the submitted version, its Polish version and, where they repeat a corrected statement, the two full versions changed as follows, with the same claims. The generative-AI paragraph of Section 6 follows the ACM Policy on Authorship of 2026-05-14: it names testing, the artifact and the figures among the uses and a third tool (retractordb #666). Section 2.2 says that R2 fingerprints explicit `SELECT` computations over stream sums, as `shareEquivalentSelectComputations()` in `src/retractor/lib/compiler.cpp` does. Section 5 states the interval rules of Σ, Θ and ~Θ (Δ = min_s Δ_s; Δ = Δ_S·Δ_b/(Δ_b − Δ_S) for Δ_b > Δ_S, and symmetrically for ~Θ), from which r = 1 + Δ/Δ_b follows for every input the compiler accepts. Section 7 gives the compile-time ratios 1.894, 1.370 and 1.328 as the peaks of the families W4, W8 and W9 over the full 46-cell compile grid and says that only one cell, `W9_Q04` (0.888), improves by more than 10%. Contribution 1 adds the R2-alone ratio 0.917 of Table 3. Figure 2 draws the canonical input A+B of the shared substrate. Four bibliography entries gain pages, a DOI or a publisher; the five mirror addresses do not change. No measurement the paper cites changes. All 40 labels keep their numbers and pages, so section, definition, theorem, equation, table and figure numbers and the pages `roadmap/readme.md` gives are those of `artifact/659`, and `roadmap/readme.md` does not change; column breaks move on pages 5 and 8 to 12, and References start one line lower on page 12 (body ends on page 12, 14 pages in all). The sentence on the scope of Θ and ~Θ in Section 10 does not change. `artifact/659` is not moved or deleted; it stays as the record of the pin the *Twenty-first trial* and the *Twenty-second trial* ran against.

**Move of 2026-12-10 (retractordb #677):** the paper pin moved from `4c06db2` (tag `artifact/677`) to `054a2b6` under a new annotated tag `artifact/677b`, so that the pin names the text meant for submission after the internal review of 2026-12-10. After `artifact/677` the submitted version and its Polish version changed in three sentences, with the same claims; the two full versions do not change. Sections 10 and 11 call the failed plan-cost model linear ("A linear plan-cost model failed on held-out families", "The failed linear cost model"), so the sentence no longer refers back to the cost-model paragraph that the 10 pt version moved out. Section 5 states the output interval rule of δ, as it already did for Σ, Θ and ~Θ: δ sets Δ to its interval argument (≥ Δ_S), as `resolveStreamIntervals` in `src/retractor/lib/compiler.cpp` does. The abstract and Section 11 state the scope of the Lean proofs as Sections 4 and 10 do: "Lean checks every startup rule and the matched-shift identity" instead of naming only the identity and the interleave tail rule. No measurement the paper cites changes, and the bibliography and the five mirror addresses do not change. All 40 labels keep their numbers and pages (the `.aux` files of both builds compared), the body still ends at the same height of page 12 (14 pages in all), so section, definition, theorem, equation, table and figure numbers and the pages `roadmap/readme.md` gives are those of `artifact/677`, and `roadmap/` does not change. `artifact/677` is not moved or deleted; it stays as the record of the pin the *Twenty-third trial* and the *Twenty-fourth trial* ran against.

**Second move of 2026-12-10 (retractordb #677):** the paper pin moved from `054a2b6` (tag `artifact/677b`) to `95093fa` under a new annotated tag `artifact/677c`, answering item P22 of the internal review of 2026-12-10. In Section 9 the sentence on window-aggregate sharing now cites Cutty (CIKM 2016) and Scotty (ACM TODS 2021) besides Krishnamurthy et al., and the sentence after µWheel says that these methods share slices or partial aggregates within one window operator rather than materialized streams; the Polish version follows, and the two full versions do not change. Both works were read in full and assessed after the coverage end date of the literature review (`LITERATURE_PROTOCOL.md` section 9.5); the 21 entries of its section 7.2 do not change. The bibliography gains these two entries, so the numbers of the entries from Carbone et al. on shift; no file of this package cites a bibliography number. No measurement the paper cites changes, and the five mirror addresses do not change. All 40 labels keep their numbers and pages (the `.aux` files of both builds compared), the body ends on page 12 (14 pages in all), so section, definition, theorem, equation, table and figure numbers and the pages `roadmap/readme.md` gives are those of `artifact/677b`, and `roadmap/` does not change. `artifact/677b` is not moved or deleted; it stays as the record of the pin the *Twenty-fifth trial* ran against.

**Move of 2026-12-13 (retractordb #678):** after the *Twenty-seventh trial* the paper pin moved from `95093fa` (tag `artifact/677c`) to `c468e83` under a new annotated tag `artifact/678`, so that the pinned text describes the engine pin `806a2cce` and the corrected K26v3 record. Section 2.2, the first contribution and Section 11 describe the R2 sharing key as a structural comparison of canonical programs, token by token (operation code, type and full value of each argument, rational interval, ordered output shape), instead of a text fingerprint; Section 10 states that the sharing campaign ran on a revision with the text key, that no collision occurred in it, and that the pinned engine with the corrected key reproduces all 84 plan dumps up to generated substrate names. Section 8 states the calibration of the source intervals and separates the stop criterion (no lost record, p99 at most 34.5% of the shortest slot) from the 184 single compute times above the longest slot in 7,198,560 slots, 25 of them at Q = 8, found after the campaign (`REPRODUCE.md` §3). The caption of Figure 3 explains the steps at Q = 4 and Q = 8 by the new query forms that enter there; Section 9 compares R1 with SDF retiming and cites Leiserson and Saxe (1991) and O'Neil and Sha (2001), both read in full (`LITERATURE_PROTOCOL.md` section 9.6); Section 8 refers to Figures 1 and 2 in its account of the R1 and R2 composition. The sentence of Section 10 on the mirror trial no longer qualifies the remeasurement as made with the previous engine revision, since the *Twenty-seventh trial* passed with `806a2cce` on x86_64 and aarch64. The Polish version and the two full versions follow. No measurement of the paper's campaigns changes, and the five mirror addresses do not change. The bibliography gains three entries (the two works above and the engine mirror, now cited in Section 10); its labels are author and year, so no number shifts. All 40 labels keep their numbers and pages (the `.aux` files of the builds of `artifact/677c` and `artifact/678` compared; only the caption text of Figure 3 differs), the body ends on page 12 at 11.799 pages in the submitted version and at 11.962 in the camera-ready preview (14 pages in all), so section, definition, theorem, equation, table and figure numbers and the pages `roadmap/readme.md` gives are those of `artifact/677c`. `check_pdf_anonymity.py` passes on the submitted PDF. `artifact/677c` is not moved or deleted; it stays as the record of the pin the *Twenty-sixth trial* and the *Twenty-seventh trial* ran against.

**Move of 2026-12-15 (retractordb #666):** after the *Twenty-eighth trial* the paper pin moved from `c468e83` (tag `artifact/678`) to `b2afb90` under a new annotated tag `artifact/666`, which carries the corrections of the simulated review and of the improvement plan of 2026-12-15. Section 6 states that a loop limit of N yields N-1 recorded slots and that the plan-size runs used limits of 400-5,760 with a 5% warm-up, in place of 20,000 input samples, which was the count of the 360 Hz anchor; it also states that both decision scripts fix the bootstrap seed and replicate count, and that the sharing script was tested on pilot data. Section 8, *Scope of the result*, and Section 10 state that the Flink part of the byte threshold reads counters of executed Flink jobs in canonical RetractorDB record bytes, not plans alone. Section 9 drops the exclusion of Simulink rate transitions and Kafka Streams state stores, whose stated reason (no peer-reviewed description) was false, and keeps the language scope of the search; `LITERATURE_PROTOCOL.md` §3.3 gives the reason both lie outside the comparison. Section 8 explains both wrong point predictions at Q = 1 by a separate computation substrate that a single monitor omits. Section 1 credits the earlier work with stream-sum commutativity and an interleave-shift law for plan choice, and states that Theorem 4.3 corrects the reversed inputs and the inverted shift ratio of that law; Section 2.2 cites the commutativity and gives the condition under which equal keys imply value equivalence; Sections 1 and 5 state that the compiler applies the startup calculus to every plan; Sections 1 and 9 describe PolyGraph as its source does (rational communication rates; the designer supplies phases and initial markings). Figure 3 (`fig:h9-price`) no longer draws the sharing curve across Q, which one sentence of *Result* now states; it sets byte reduction against the median slot-time ratio at Q = 8, with the three families of Table 3 and two descriptive post hoc profiles of F9-X (R2 only: 16.7%, 0.892 [0.886, 0.894]; R1 only: 50.0%, 0.778 [0.774, 0.794]; [`roadmap/examples.md`](roadmap/examples.md), *Open circles in Figure 3*). Section 8 states how the monitors are distributed over the textual forms, and Section 11 narrows the time claim to: neither reduction alone determines the change in slot compute time. The Polish version and the two full versions follow. No measurement of the paper's campaigns changes, the bibliography keeps its 59 entries, and the five mirror addresses do not change. The 40 labels keep their numbers; `fig:h9-grid` is renamed `fig:h9-price`, and two section labels move one page later, Section 2 to page 3 and Section 3 to page 4 (the `.aux` files of the builds of `artifact/678` and `artifact/666` compared), so the page column of the section map in `roadmap/readme.md` was updated before this move (`54d0850`). The body ends on page 12 at 11.830 pages in the submitted version and at 11.962 in the camera-ready preview (14 pages in all). `check_pdf_anonymity.py` passes on the submitted PDF. `artifact/678` is not moved or deleted; it stays as the record of the pin the *Twenty-eighth trial* ran against.

**Move of 2026-12-17 (retractordb #666):** after the *Thirtieth trial* the paper pin moved from `3d0b7dd` (tag `artifact/666b`) to `6380b59` under a new annotated tag `artifact/666c`, which carries the correction after the internal review of 2026-12-16. Sections 6 and 7 separate the campaign measurements from the audit of the scheduling change: the audit measured the `ALGSTRUCT/STRUCT` ratio only in `W2_Q32` (-0.0077) and `W3_d3` (-0.0126), and the paper no longer extends a 0.8-1.3% bias to W8 and W9; `W9_Q08` stays neutral on the K6c measurement itself. Section 8 states that byte savings over minimal ablation round to 0.0% at Q <= 2, and that with one monitor per form R2 can save work while adding writes to a new substrate, citing the two-monitor R2 example of [`roadmap/examples.md`](roadmap/examples.md) (*Fewer computations can mean more writes*, added in `96eaa25`). The camera-ready bibliography cites this package at `96eaa25`, the entry point before this move, as decided on 2026-12-04. The Polish version and the two full versions follow. No measurement of the paper's campaigns changes; Tables 2 and 3, Figure 3, thresholds and verdicts stay as they were, the bibliography keeps its 59 entries, the 40 labels keep their numbers and pages, and the five mirror addresses do not change. The body ends on page 12 at 11.729 pages in the submitted version and at 11.893 in the camera-ready preview (14 pages in all). `artifact/666b` is not moved or deleted; it stays as the record of the pin the *Thirtieth trial* ran against.

**Second move of 2026-12-17:** the documentation pin moved from `514705d` to `82c05f7`, the head of `documentation-rdb` after the editorial review of 2026-12-17. Five commits separate the revisions (88 files, mostly in the appendices, the regenerated examples under `regen/`, the language, compilation and mathematical-foundations chapters). They bring the documentation in line with engine 0.1.15: the `LOOP` reading with `--until-eof` (retractordb #676), syntax highlighting of RQL, the integration-test appendix and corrected examples. The mathematical-foundations and query-compilation chapters are shorter; the paper and this package refer to none of the removed passages. The move was made with `bin/move_pin.sh`: `verify_pins.sh snapshot` and `bin/review.sh` on a simulated mirror of the new pins passed in a fresh pinned workspace (8 groups, 34 of 34 COUNT lines), `INPUTS.tsv` came out unchanged (83 inputs), and `doc_drift_scalar_functions` of the engine pin passes against `82c05f7` (21 functions). `REMEASURE.tsv` does not depend on this pin. The engine, experiment, bundles and paper pins do not change.

**Second move of 2026-12-18:** the documentation pin moved from `82c05f7` to `6f45f65`, one commit later, which corrects the description of the ECG pipeline in `usage-examples/ecg-visualization-mit-bih.md` and in the figure `assets/qrs_pipeline_arytmia.svg`. The first stage is now described as what it computes: a 25-tap low-pass FIR filter, designed from the band edges 5 and 15 Hz of an ideal band-pass filter, whose response after truncation with a 25-sample Hamming window peaks at 0 Hz; only the first two stages in series have a band-pass response. The example now says that its five stages are inspired by the Pan-Tompkins algorithm rather than an implementation of it. No coefficient, query or number of the page changes. The paper revision `82d6d7a` makes the same correction; it is not yet under a tag, so the pinned text (`artifact/666c`) still calls the coefficients of the first stage those of a 5-15 Hz bandpass. The move was made with `bin/move_pin.sh`: no added line of the delta matches an identifying term, `verify_pins.sh snapshot` and `bin/review.sh` on a simulated mirror of the new pins passed in a fresh pinned workspace (8 groups, 34 of 34 COUNT lines), `INPUTS.tsv` came out unchanged (83 inputs), and `doc_drift_scalar_functions` of the engine pin passes against `6f45f65` (21 functions). `REMEASURE.tsv` does not depend on this pin. The engine, experiment, bundles and paper pins do not change. The re-pointing of the mirrors and the acceptance trial on the delta, together with those of the experiment pin `a5c48f9`: `MIRROR_TRIAL.md`, *Thirty-third trial*.

**Move of 2026-12-16 (retractordb #666):** after the *Twenty-ninth trial* the paper pin moved from `b2afb90` (tag `artifact/666`) to `3d0b7dd` under a new annotated tag `artifact/666b`, which carries the edit after the simulated review of 2026-12-16. Section 2.1 now holds the specification study: RQL, Python slot loops and Flink operators match a shared oracle in all 15 cases, and the preregistered edit-site count was uninformative because a constant can be changed at one site in each implementation; the former Section 2.3 is gone. Contribution 2 states that the compiler uses the startup boundaries even where nothing is shared, and contribution 3 keeps the 1.6-30.0% token and 1-3 node reductions. Section 4 states that the non-commutativity example of the interleave needs zero origins; the K24e status in Section 5 states that the later fix of the oracle's search limit left the generator and the verdict procedure unchanged, and that the fresh second seed tests the implementation, not the derivation of the rules. Section 7 gives the compile-time medians behind the largest compile-time ratio of 1.894 in `W4_Q32` (9.74 and 18.45 ms for `STRUCT` and `ALGSTRUCT`). Section 8 states that every family uses in-memory substrates and what the manual Flink plan reproduces; it explains the higher median and lower p99 of F9-R1 at Q = 1 by the phase counts of substrate writes (`results_20261116_issue623_step1/`), gives the F9-R2 time ratio rising from 0.862 at Q = 4 to 0.975 at Q = 32 at a constant 50% byte reduction ([`roadmap/examples.md`](roadmap/examples.md), *Time ratios by Q*), and states that F9-R1 meets the 1.05 bound (upper limit 0.993) while R1's timing effect stays unresolved. Section 9 gives the search scope as English-language literature (`LITERATURE_PROTOCOL.md` §9.3), and Section 10 attributes the comparison of the 27 shipped examples to the record of this package instead of naming an engine revision. The Polish version and the two full versions follow. No measurement of the paper's campaigns changes, thresholds, campaign composition and verdicts stay as they were, the bibliography keeps its 59 entries, and the five mirror addresses do not change. Of the 40 labels, `sec:spec` (the former Section 2.3) is removed and `sec:architecture` (Section 2.1, page 2) is added; the others keep their numbers. In the submitted version three move one page earlier, Section 2 to page 2, Section 3 to page 3 and Table 1 to page 6 (the `.aux` files of the builds of `artifact/666` and `artifact/666b` compared), so the page column of the section map in `roadmap/readme.md` was updated before this move (`bf8b6c1`). The body ends on page 12 at 11.729 pages in the submitted version and at 11.893 in the camera-ready preview (14 pages in all). `check_pdf_anonymity.py` passes on the submitted PDF. `artifact/666` is not moved or deleted; it stays as the record of the pin the *Twenty-ninth trial* ran against.

**Removal of 2026-11-09 (retractordb #594):** the Polish documentation `dokumentacja-rdb` left the package. The free plan of the mirror service allows five anonymized repositories per account, and the bundles mirror `retractordb-binaries` needed the fifth place, so the mirror `dokumentacja-rdb` was removed on 2026-11-09. The paper does not cite it. Its last pin was `f8c4bdc08f154acd9945af76857fe1168f3c79d5`; the English documentation `documentation-rdb`, pinned above at `aa9f9d4`, was derived from that revision and is the documentation the package carries. `bin/checkout.sh` no longer clones the Polish repository and `bin/verify_pins.sh` no longer checks it. Earlier records that name it (the moves above, `MIRROR_TRIAL.md` up to *Seventh trial*) describe the state of their date and are left as they were.

**The three source repositories that `bin/checkout.sh` clones are public and
required; `rdb-binaries` is public and needed only by `--remeasure` (§7). The
paper repository is neither (decision D-6, 2026-08-23).** `paper-arXiv` carries the paper before review and
stays private until publication; it is pinned here **as provenance only** — so
that the question "which revision of the paper do these numbers belong to" has
an answer. No reproduction mode reads it: `bin/reproduce_analytic.sh` and
`bin/reproduce_measure.sh` contain not a single reference to it.

`bin/checkout.sh` attempts to clone it and **carries on** if it cannot;
`bin/verify_pins.sh` then prints `SKIP` with the pinned SHA. Requiring it blocked
the whole package: an outsider with the public URL got four repositories and
exit code 2 from the provenance gate, with no way to regenerate anything.

## 2. Two pinning axes

### 2.1. Code for reproduction and new measurements

The engine code and the tooling come from the full SHA
`806a2cce24475acd0bb316af3b95b77cead90db0`. A result obtained on it is a **new
reproduction**, not a historical measurement from the paper's tables.

The pin was bumped on 2026-12-13 from `0a4657087384f4c99ad667bccadf6e80a6e57eee` (retractordb #678, pull request #679). Thirty-seven commits separate the revisions; `VERSION` stays at 0.1.14 and `math_proofs/` is byte-identical to `0a465708` (and `a11f1a1d`). In `src/`, three code files change: `src/retractor/lib/compiler.cpp` replaces the `std::ostringstream` diagnostic fingerprint in `shareEquivalentSelectComputations()` with structural comparison of canonical keys (exact rational `rInterval`, structural `FROM` tree with `#if RDB_OPT_COMMUTATIVE_ADD` child ordering, ordered field shapes and token-by-token field programs distinguishing `command_id`, `rdb::descFldVT` alternative index, bitwise `float`/`double` values and string boundaries, plus a `windowGroups.empty()` guard and `rdb::flatElementCount` slot indexing), eliminating silent sharing collisions between distinct float/double literals, mixed operand types (e.g. `int(2)` vs. `float(2.0f)`) and crafted string literals; `src/qry/qry.cpp` and `src/qry/qry.hpp` fix the wall-clock silence timer and limit/end-of-stream handling in `xqry` (retractordb #669); `src/include/rqlFunctions.hpp` changes only in comments. The historical H9 timing campaign (`856ee54b`, §2.2) and its frozen archives remain unchanged. Checks on the new pin:

- before-and-after verification of the P0.1 collision reproducers (`pair.rql`, `same_order.rql`, `type_bug2.rql`) and positive control (`pos.rql`) on the packaged bundles of `806a2cce` (§7): on all four x86_64 profiles and on aarch64 `DEFAULT` and `NO_R2_CANON` under qemu, `pair.rql` (`1.234561` vs. `1.234562`, `A+B` vs. `B+A`) and `same_order.rql` (`A+B` vs. `A+B`) no longer share (`m1 = 12345610`, `m2 = 12345620`, where `0a465708` returned `12345610` in `m2`), `type_bug2.rql` (`/2` vs. `/2.0`) no longer shares (`[0, 1, 1, 2, 2]` vs. `[1, 1, 2, 2, 3]`), and `pos.rql` (`1.234561` vs. `1.234561`) still shares in `DEFAULT` and `NO_R1_FACTOR` while staying separate in `NO_R2_CANON` and `NO_R1_NO_R2`;
- across all 21 frozen K26v3 H9 programs (`F9_R1`, `F9_R2`, `F9_X`, `Q = 1..32` and all three `controls` files) in all four x86_64 profiles (`DEFAULT`, `NO_R2_CANON`, `NO_R1_FACTOR`, `NO_R1_NO_R2`), `xretractor --onlycompile` on the bundles of `806a2cce` produces 84 of 84 plans byte-identical to `0a465708` (0 diffs);
- the six R1 and R2 listings of [`roadmap/examples.md`](roadmap/examples.md), and the first of them with `VAR g = 0` added, give with the x86_64 bundles of `806a2cce` and `0a465708` in `DEFAULT`, `NO_R1_FACTOR` and `NO_R2_CANON` the same plans (`-c`) and exit codes (21 of 21 identical); `examples/ecg/rec205_h10/rec205-offload.rql` is byte-identical to `0a465708` and produces the same plan (`-c`) with the `DEFAULT` bundles of both revisions;
- in a Debug build of the pinned tree, `ninja test` passes (383 of 383, with the two expected `foreign-uid` skips), including `doc_drift_scalar_functions` (21 functions, both documentations), `proof_drift` (242 theorems in `Profs/`, 126 about the engine, 126 with a test) and `ut_proofOracle`; `REPRODUCE.md` §6 proof mode was not rerun because `math_proofs/` is byte-identical to `0a465708`;
- the analytic run of `bin/move_pin.sh --apply` on a fresh pinned workspace gave `INPUTS.tsv` unchanged (83 inputs), and `bin/review.sh` on a simulated mirror of the new pins passed with 8 groups and 34 of 34 COUNT lines;
- the remeasure path from the bundles of `806a2cce` (§7): every deterministic quantity is identical to the stored result except the one counter line of the last point below, and `bin/review.sh --remeasure` on a simulated mirror of the new pins passes on x86_64 with 7 groups and 14 of 14 COUNT lines, the 266 inputs matching `REMEASURE.tsv`; from the live mirrors it passes on x86_64 and on aarch64 with the same 14 `COUNT` lines (`MIRROR_TRIAL.md`, *Twenty-seventh trial*);
- the 360 Hz timing anchor was not re-measured: R648 K18e carries over to `806a2cce` (§3), because neither the slot loop (`executor_rt.cpp`, `executorsm*.cpp`) nor the K18 plan changes;
- one compile log of the H9 evidence changes in one line, and the `plans` group of `bin/reproduce_remeasure.sh` admits exactly that change (decision of 2026-12-13, retractordb #678): in `plans/DEFAULT/F9_X_controls.stderr` of `rdb-experiment/results_20261103_R593_H9/corpus_validation`, `REWRITE_APPLIED r1=1 r2=1 r3=0` becomes `REWRITE_APPLIED r1=1 r2=2 r3=0`, and the group reports it as `plan_logs_known_r2_change=1/1`. Any other difference, in that log too, still fails the group, and all 88 plan dumps must stay byte-identical. The R2 counter counts the `STREAM_ADD` nodes whose sharing key needed a child swap, so its value depends on the order of the key. `0a465708` ordered keys by their text, and `806a2cce` orders them by structure: in the near-miss monitor `h1` of `F9_X_controls.rql`, `((HA>2)#(HB>1)) + ((HC>2)#(HD>2))`, the text order compared the sources `HA` and `HC`, while the structural order compares the child programs first (`PUSH_STREAM` before `STREAM_TIMEMOVE`) and swaps. The swap happens in the key only. The plan, the sharing groups and every public value stay the same. The 72 logs of the `F9_*_Q*` programs, from which `mechanism.tsv` takes its `r1` and `r2` columns, are byte-identical, and the gates read the plans, not the counter. `bin/compare_r2_counter.py` compiles a corpus with two bundles and compares the line: with the `DEFAULT` x86_64 bundles of `0a465708` and `806a2cce`, over the 9,356 `*.rql` files of `retractordb/test`, `retractordb/examples` and the H9 `rql/` directory, 3 files differ, each in that line alone. They are the two copies of `F9_X_controls.rql` (`r2` 1 to 2) and `examples/ecg/rec205_h10/rec205-offload.rql` (`r2` 1 to 0, where the text order put `SOURCE{mwi_thr}` before `SOURCE{mwi}` because `_` sorts before `}`). No group compares the counter of `rec205-offload.rql`. The 13 files with R2 applications in the K4 survey of 2026-07-28 (`results_20260728_K4`, the "18 R2 applications across 13 files" of the paper) are among the 9,356, in their current versions under `test/IntegrationTest/` and `examples/`, and give the same count with both bundles. Restoring the old count in the engine was not chosen: no structural order restores both changed files, and the counter is not a quantity of the paper.

The pin was bumped on 2026-12-06 from `1559413f6e2294db291233cd3ff2a4b40d6a57bd` (retractordb #664; the fix of the check is #663). Three commits separate the revisions, two of them merges, and the one file they change is `test/doc_drift_scalar_functions.py`: `src/`, `math_proofs/`, `examples/` and `VERSION` (0.1.14) are byte-identical to `1559413f`, and the `build-info.txt` of each new bundle differs from the bundle of `1559413f` only in the revision and the build time. The reason for the move is the documentation pin `514705d` (§1, *Move of 2026-12-06*). Checks on the new pin:

- the backward-compatibility check of the corpus (`paper-arXiv/measurment-tool/check_backward_corpus_compatibility.sh`, private like the paper) run with the DEFAULT bundle of `0a465708` against the DEFAULT bundle of `1559413f` (§7), in its groups `plans` and `ecg`, as for `1559413f`, reports no unaccepted divergence: 715 plans (679 equal, 36 rejected by both engines, none accepted only by the new one); of the 224 copies in `current/`, 170 are byte-identical to the migrated plans of the engine under test and 54 identical modulo the migration M1; the three channels of `fig:qrs` without a value divergence;
- the six R1 and R2 listings of [`roadmap/examples.md`](roadmap/examples.md), and the first of them with the line `VAR g = 0` added, give with the x86_64 bundles of `0a465708` and of `1559413f`, in the profiles DEFAULT, NO_R1_FACTOR and NO_R2_CANON, the same plans (`-c`), the same stored values and the same exit codes; `examples/ecg/rec205_h10/rec205-offload.rql` of the engine pin, from which the ECG listing of Section 3 of paper revision `3c0c9a1` is taken, gives the same plan (`-c`) with the DEFAULT bundles of both revisions;
- on the pinned tree `doc_drift_scalar_functions` passes against the documentation pin `514705d` (21 functions, both documentations) and `proof_drift` passes (242 theorems in `Profs/`, 126 of them about the engine, 126 with a test); the check of `1559413f` fails against `514705d` with `int`, `float`, `real` and `str`. `ut_proofOracle` and the proof mode of `REPRODUCE.md` §6 were not rerun, because `src/` and `math_proofs/` are byte-identical to `1559413f`;
- the analytic run of `bin/move_pin.sh --apply` on a pinned workspace, once for the engine pin and once for the documentation pin, gave `INPUTS.tsv` unchanged (83 inputs), and `bin/review.sh` on a simulated mirror of the new pins passed with 8 groups and 34 of 34 COUNT lines;
- the remeasure path from the bundles of `0a465708` (§7): every deterministic quantity is identical to the stored result, and `bin/review.sh --remeasure` on a simulated mirror of the new pins, with no git, compiler or cmake on `PATH`, passes on x86_64 (3710 s) and on aarch64 (the pi400, from a copy of the same simulated mirror, 6845 s) with the same 14 of 14 COUNT lines on both, unchanged from `1559413f`. Both runs started from an archive of the committed entry point `1683bdb` with the new pins;
- the 360 Hz timing anchor was not re-measured: R648 K18e carries over to `0a465708` (§3).

The pin was bumped on 2026-12-05 from `a11f1a1ddeb3f6e3ec1e0ba5d577145ed99a1d8d` (retractordb #659; pull requests #661 and #662). Eight commits separate the revisions; `VERSION` stays at 0.1.14 and `math_proofs/` does not change. In `src/` they add to `DECLARE` the keyword `LOOP` and the abbreviations `INT`, `BFILE` and `TFILE` (`RQL.g4` and its generated parser; `RQLParser.cpp` rejects `LOOP` together with `ONESHOT` and on a `DEVICE`), exempt a `LOOP` declaration from the `ONESHOT` that `--until-eof` puts on every declaration (`executorsm.cpp`, `executorsmAdHoc.cpp`, `launcher.cpp` and the embedded engine), and change `xqry`: its gnuplot output draws one frame per drained queue instead of one per row, and after a silence it tells a client dropped by the server from a silent stream. Outside a `LOOP` declaration no code that compiles a plan, computes a slot or emits a record changes, and no `.rql` file of the corpus or of `rdb-experiment` uses the new keywords. The last commit, `1559413f`, changes only `scripts/macos-build.sh`. Checks on the new pin:

- the backward-compatibility check of the corpus (`paper-arXiv/measurment-tool/check_backward_corpus_compatibility.sh`, private like the paper) run with the DEFAULT bundle of `1559413f` against the DEFAULT bundle of `a11f1a1d` (§7), in its groups `plans` and `ecg` (scope decided on 2026-12-05: the other five groups replay runs and artifacts whose code the delta does not change), reports no unaccepted divergence: 715 plans (679 equal, 36 rejected by both engines, none accepted only by the new one); of the 224 copies in `current/`, 170 are byte-identical to the migrated plans of the engine under test and 54 identical modulo the migration M1, as for R651; the three channels of `fig:qrs` without a value divergence;
- the six R1 and R2 listings of [`roadmap/examples.md`](roadmap/examples.md), and the first of them with the line `VAR g = 0` added, give with the x86_64 bundles of `1559413f` and of `a11f1a1d`, in the profiles DEFAULT, NO_R1_FACTOR and NO_R2_CANON, the same plans (`-c`), the same stored values and the same exit codes; the ECG listing of Section 3 of paper revision `3c0c9a1`, with the file's input paths, is the code of `rec205-offload.rql` without `ecg_raw` and `qrs_ship` and compiles with the DEFAULT bundle of `1559413f`;
- in a Debug build of the pinned tree `proof_drift` passes (242 theorems in `Profs/`, 126 of them about the engine, 126 with a test), and so do `ut_proofOracle` (75 of 75 cases) and `doc_drift_scalar_functions` against the documentation pin `e433a8d`; the proof mode of `REPRODUCE.md` §6 was not rerun, because `math_proofs/` is byte-identical to `a11f1a1d`;
- the analytic run of `bin/move_pin.sh --apply` on a pinned workspace gave `INPUTS.tsv` unchanged (83 inputs), and `bin/review.sh` on a simulated mirror of the new pins passed with 8 groups and 34 of 34 COUNT lines;
- the remeasure path from the bundles of `1559413f` (§7): every deterministic quantity is identical to the stored result, and `bin/review.sh --remeasure` on a simulated mirror of the new pins, with no git, compiler or cmake on `PATH`, passes on x86_64 (about 3770 s) and on aarch64 (the pi400, from a copy of the same simulated mirror, 6826 s) with the same 14 of 14 COUNT lines on both, unchanged from `a11f1a1d`. Both runs started from the uncommitted entry point with the new pins;
- the 360 Hz timing anchor was not re-measured: R648 K18e carries over to `1559413f` (§3).

The pin was bumped on 2026-11-28 from `7e5659f4c070b39f1c1a711217fb98548ca60cf4` (retractordb #651). Ten commits separate the revisions, two files of `src/` among them, and neither touches the computation of a plan: a comment in `src/retractor/lib/executorsm.hpp` and the default initialization of the `Colors` fields in `src/rdb/xtrdbTypes.hpp` (undefined behaviour in `xtrdb` with `noprompt`). `executor_rt.cpp`, `executorsm*.cpp`, `compiler.cpp`, `SOperations.hpp` and `dataModel.cpp` do not change, and `VERSION` stays at 0.1.14. The reason for the move is the scope of the Lean proofs of the de-interleaves Θ and ~Θ: at `7e5659f4` their origin and tail rules hold only under the interval relation of an interleave (`theta_ratio`), and retractordb #651 derives that relation from the compiler's interval rule for a de-interleave, so the rules hold over every input the compiler accepts, such as `qrs_feat&1/324` over a stream sum in the ECG example. The derivation is a theorem (`dehash_interval_inverse`, with `theta_ratio_compiler`, `theta_leastTail_compiler`, `ntheta_leastTail_compiler` and the layer-A counterparts `thetaStartupLatencyCpp_exact_compiler` and `nthetaStartupLatencyCpp_exact_mod_compiler`); that the compiler applies the rule is confirmed by the test `ProofOracle.dehash_interval_inverse`, not by a proof (`MAP.md`, *Formal proofs*; `REPRODUCE.md` §6). The versions of Lean, Mathlib and Verso move from v4.33.0 to v4.36.0, and the files of `Profs/` become Lean modules; the statements of the theorems do not change. What carries the paper's products over to it (campaign R651, `rdb-experiment/results_20261128_R651/`):

- both seeds of K24e (35,835 and 35,703 node observations) and of K24f (36,162 and 36,089), rerun on `a11f1a1d` with the campaigns' own generators, give CSV files byte for byte equal to the stored `raw/` ones;
- the backward-compatibility check of the corpus (`paper-arXiv/measurment-tool/check_backward_corpus_compatibility.sh`, private like the paper) run on `a11f1a1d` against a clean build of `7e5659f4` reports no unaccepted divergence in any of its seven groups: 715 plans (679 equal, 36 rejected by both engines, none accepted only by the new one; 3 more than for R648, the plans of R648 K18e added with the experiment pin `0517298`), 67 runs, 48 artifact trees, the 13 bridge cases of G3, both seeds of K24e and of K24f byte for byte, and `fig:qrs`. Of the 224 copies in `current/`, 170 are byte-identical to the migrated plans of the engine under test and 54 identical modulo the migration M1, as for R648. The delta changes the printout of no plan of the corpus, rejects no plan that `7e5659f4` accepts and changes the result of no run;
- each of the 27 `.rql` programs in `examples/` compiles with all five optimizer switches on and with all five off, and the printed plans of both modes are byte-identical; three positive controls give different printouts;
- the proof mode of `REPRODUCE.md` §6 on a fresh pinned workspace, with Lean, Mathlib and Verso v4.36.0 fetched by `install-lean.sh`: `render.sh` prints `AKSJOMATY: OK` for 316 theorems (307 at `7e5659f4`) and ends with `DOWODY: OK`, `proof_drift` and `ut_proofOracle` pass (75 of 75 cases), and the engine-level coverage of the theorems is 126 of 126 (`MAP.md`, *Formal proofs*); `doc_drift_scalar_functions` and `proof_drift` pass against the documentation pins `e3e142b` and `e433a8d`;
- the full analytic run on a fresh workspace at the final pins regenerated eight groups out of eight, `fig:qrs` included, and `bin/review.sh` on a simulated mirror of these pins passed with 34 of 34 COUNT lines;
- the remeasure path from the bundles of `a11f1a1d` (§7): every deterministic quantity is identical to the stored result, and `bin/review.sh --remeasure` on a simulated mirror of the new pins, with no git, compiler or cmake on `PATH`, passes on x86_64 (3708 s) and on aarch64 (the pi400, from a copy of the same simulated mirror, 6834 s) with the same 14 of 14 COUNT lines on both, unchanged from `7e5659f4`. Both runs started from the archive of the entry-point commit `2f92f5c`;
- the 360 Hz timing anchor was not re-measured: R648 K18e carries over to `a11f1a1d` (§3).

The pin was bumped on 2026-11-24 from `758be53b3b8339d176dc678f9a75a259b8926925` (retractordb #649). Twenty-three commits separate the revisions, 28 files of `src/` among them; `VERSION` stays at 0.1.14, and the versions of Lean, Mathlib and Verso do not change. The reason for the move is layer A of the Lean proofs of retractordb #634, which `758be53b` does not carry: the functions of `src/include/SOperations.hpp` rewritten in Lean over checked C++ arithmetic, each proved to give a defined value equal to the model's definition under explicit range conditions, with a test per function that the rewrite equals the C++ code on a grid (`MAP.md`, *Formal proofs*; `REPRODUCE.md` §6, with what layer A does not establish). The move also moves the engine, by corrections of arithmetic range. Retractordb #635 and #644: the tails of Θ, ~Θ, `-` and `+` and of the interleave `#` were computed in `rational<int>` without a range guard and could be silently understated. Retractordb #636: the read maps of `#`, the deinterleave operators, `-` and `+` in `SOperations.hpp` are exact up to the record index `INT_MAX`. Retractordb #637: history capacities are computed exactly, and a capacity outside `int` rejects the plan. Retractordb #640: the instant of a slot in `src/retractor/lib/executor_rt.cpp` no longer lives in `rational<int>`, which bounded the working time (the horizon of the time axis), and `xqry --horizon` and `timing.horizon` in `retractor.toml` are added. Retractordb #647: a logical origin above `INT_MAX` through `>N` and a record window is a plan error. What carries the paper's products over to it (campaign R648, `rdb-experiment/results_20261124_R648/` and `results_20261124_R648_K18e/`):

- both seeds of K24e (35,835 and 35,703 node observations) and of K24f (36,162 and 36,089), rerun on `7e5659f4` with the campaigns' own generators, give CSV files byte for byte equal to the stored `raw/` ones;
- the backward-compatibility check of the corpus (`paper-arXiv/measurment-tool/check_backward_corpus_compatibility.sh`, private like the paper) run on `7e5659f4` against a clean build of `758be53b` reports no unaccepted divergence in any of its seven groups: 712 plans (676 equal, 36 rejected by both engines, none accepted only by the new one; 3 more than for R631, added with the experiment pin `b3ca436`), 67 runs, 48 artifact trees, the 13 bridge cases of G3, both seeds of K24e and of K24f byte for byte, and `fig:qrs`. Of the 224 copies in `current/`, 170 are byte-identical to the migrated plans of the engine under test and 54 identical modulo the migration M1, as for R631. None of the corrections changes the printout of any plan of the corpus, rejects a plan that `758be53b` accepts, or changes the result of any run;
- each of the 27 `.rql` programs in `examples/` compiles with all five optimizer switches on and with all five off, and the printed plans of both modes are byte-identical; three positive controls give different printouts;
- the proof mode of `REPRODUCE.md` §6 on a fresh pinned workspace: `render.sh` prints `AKSJOMATY: OK` and ends with `DOWODY: OK`, `proof_drift` and `ut_proofOracle` pass (72 of 72 cases), and the engine-level coverage of the theorems is 118 of 118 (`MAP.md`, *Formal proofs*); `doc_drift_scalar_functions` and `proof_drift` pass against the documentation pins `00e5717` and `e3e142b`;
- the full analytic run on a fresh workspace at the final pins regenerated eight groups out of eight, `fig:qrs` included, and `bin/review.sh` on a simulated mirror of these pins passed with 34 of 34 COUNT lines;
- the remeasure path from the bundles of `7e5659f4` (§7): every deterministic quantity is identical to the stored result, and `bin/review.sh --remeasure` on a simulated mirror of the new pins, with no git, compiler or cmake on `PATH`, passes on x86_64 (3705 s) and on aarch64 (the pi400, from a copy of the same simulated mirror, 6830 s) with the same 14 of 14 COUNT lines on both, unchanged from `758be53b`. Both runs started from the archive of the entry-point commit `b77d999`;
- the 360 Hz timing anchor was re-measured on `7e5659f4` (R648 K18e, §3).

The pin was bumped on 2026-11-22 from `16c516f9eb76c473d5ff8510a2a812b8c23a893d` (retractordb #632). Twenty-two commits separate the revisions. The reason for the move is the Lean formalization of the plan composition (retractordb #630 and #631), which `16c516f9` does not carry: the startup boundaries of the operators of Table 1, their composition into exact origins and least tails of a whole plan, and the preservation of records by an R1 rewrite at every node downstream of it (`MAP.md`, *Formal proofs*; `REPRODUCE.md` §6, with what the model assumes and leaves out). The move also moves the engine. Retractordb #626 keeps R1 from factoring shifts through an interleave in a plan that reads a `VAR` variable; `ce2c65eb` validates the interval of the deinterleave operators `&` and `%` in `src/retractor/lib/compiler.cpp`; retractordb #621 rejects an unknown option of `xtrdb`; clang-tidy fixes touch six more files of `src/`; `VERSION` goes from 0.1.12 to 0.1.14. What carries the paper's products over to it (campaign R631, `rdb-experiment/results_20261121_R631/` and `results_20261122_R631_K18d/`):

- both seeds of K24e (35,835 and 35,703 node observations) and of K24f (36,162 and 36,089), rerun on `758be53b` with the campaigns' own generators, give CSV files byte for byte equal to the stored `raw/` ones;
- the backward-compatibility check of the corpus (`paper-arXiv/measurment-tool/check_backward_corpus_compatibility.sh`, private like the paper) run on `758be53b` against a clean build of `16c516f9` reports no unaccepted divergence in any of its seven groups: 709 plans (673 equal, 36 rejected by both engines, none accepted only by the new one; 27 more than for R618, added with the experiment pin `ff5a116`), 67 runs, 48 artifact trees, the 13 bridge cases of G3, both seeds of K24e and of K24f byte for byte, and `fig:qrs`. Of the 224 copies in `current/`, 170 are byte-identical to the migrated plans of the engine under test and 54 identical modulo the migration M1, as for R618. Neither #626 nor `ce2c65eb` changes the printout of any plan of the corpus or the result of any run. A first iteration of the check, also without divergence, is not counted: its reference binary for `16c516f9` reported another revision in its build identity (`results_20261121_R631/PREDECLARATION-2.md`);
- each of the 27 `.rql` programs in `examples/` compiles with all five optimizer switches on and with all five off, and the printed plans of both modes are byte-identical; three positive controls give different printouts;
- the proof mode of `REPRODUCE.md` §6 on a fresh pinned workspace: `render.sh` ends with `DOWODY: OK`, `proof_drift` and `ut_proofOracle` pass (54 of 54 cases), and the engine-level coverage of the theorems is 86 of 86 (`MAP.md`, *Formal proofs*); `doc_drift_scalar_functions` and `proof_drift` pass against the documentation pin `00e5717`;
- the full analytic run on a fresh workspace at the final pins regenerated eight groups out of eight, `fig:qrs` included, with its QRS complexes at `x=122` and `x=365`, and `bin/review.sh` on a simulated mirror of these pins passed with 34 of 34 COUNT lines;
- the remeasure path from the bundles of `758be53b` (§7): every deterministic quantity is identical to the stored result, and `bin/review.sh --remeasure` on a simulated mirror of the new pins, with no git, compiler or cmake on `PATH`, passes on x86_64 (3707 s) and on aarch64 (the pi400, from a copy of the same simulated mirror, 6836 s) with the same 14 of 14 COUNT lines on both, unchanged from `16c516f9`. Both runs started from the archive of the entry-point commit `b36a6aa`; a first x86_64 attempt stopped before measuring anything, because the shell that started it named the engine binary on its command line and the guard of `run_main_rdb.sh` refused to start next to it;
- the 360 Hz timing anchor was re-measured on `758be53b` (R631 K18d, §3).

The pin was bumped on 2026-11-11 from `e389edd3596e4b83b6f3f4a9e238905a91c667b4` (retractordb #618). Two merges separate the revisions. Retractordb #613 corrects the examples: nine files of `examples/`, four of them `.rql` programs, nothing in `src/`. Retractordb #617 changes how the compiler computes the tail of the interleave operator `#`: `HashStartupLatency()` in `src/include/SOperations.hpp` now evaluates it in closed form, in O(1) for every phase period, where `e389edd3` scanned one phase period and, above `kHashPhaseScanLimit = 100000`, fell back to a bound that overestimates; `computeStartupLatency()` in `src/retractor/lib/compiler.cpp` gains a range guard that rejects a plan whose tail does not fit in `int`. That the closed form equals the maximum over the period is the theorem `exactInterleaveTail_closed` of `math_proofs/Profs/InterleaveTailExact.lean`. What carries the paper's products over to it (campaign R618, `rdb-experiment/results_20261111_R618/` and `results_20261111_R618_K18c/`):

- both seeds of K24e and of K24f, rerun on `16c516f9` with the campaigns' own generators, give CSV files byte for byte equal to the stored `raw/` ones. On the confirmation seed `20260820` of K24e the largest phase period `p+q` of a `#` node is 31,841, below the scan limit of `e389edd3`, so the old pin computed these tails exactly as well;
- the backward-compatibility check of the corpus (`paper-arXiv/measurment-tool/check_backward_corpus_compatibility.sh`, private like the paper) run on `16c516f9` against `e389edd3` reports no unaccepted divergence in any of its seven groups: 682 plans (36 rejected by both engines, none accepted only by the new one; the three accepted divergences of the previous check are now rejected by both engines and unused), 67 runs, 48 artifact trees, the 13 bridge cases of G3, both seeds of K24e and of K24f byte for byte, and `fig:qrs`. Of the 224 copies in `rdb-experiment` `current/`, 170 are byte-identical to the migrated plans of the engine under test and 54 are identical once their `to_integer(...)` wrapping is removed: the copies record the migration M1 against `40c28dbe`, which against `e389edd3` adds nothing;
- each of the 27 `.rql` programs in `examples/` compiles with all five optimizer switches on and with all five off, and the printed plans of both modes are byte-identical; three positive controls give different printouts, so the comparison can see a difference;
- the full analytic run on a fresh workspace at the final pins regenerated eight groups out of eight, `fig:qrs` included, with its QRS complexes at `x=122` and `x=365`;
- the proof mode of `REPRODUCE.md` §6: `proof_drift` and `ut_proofOracle` pass, and the engine-level coverage of the theorems is 41 of 41 (`MAP.md`, *Formal proofs*);
- the remeasure path from the bundles of `16c516f9` (§7): every deterministic quantity is identical to the stored result, and `bin/review.sh --remeasure` on a simulated mirror of the new pins, with no git, compiler or cmake on `PATH`, passes on x86_64 (3707 s) and on aarch64 (the pi400, from a copy of the same simulated mirror, 6849 s) with the same 14 of 14 COUNT lines on both, unchanged from `e389edd3`;
- the 360 Hz timing anchor was re-measured on `16c516f9` (R618 K18c, §3).

The pin was bumped on 2026-11-07 from
`40c28dbefec8324df45365d863050fc577623768` (retractordb #593, step 8). **This
bump moves the engine far**: 466 commits, 153 of them in `src/`, separate the two
revisions. Among them are the current source declarations `BINFILE` /
`TEXTFILE` / `DEVICE` (retractordb #346), a RATIONAL result type for `SUMC`,
`AVG`, `MIN` and `MAX` over an integer field where the old pin truncated to
INTEGER, compile errors for plans the old pin accepted and computed differently
from what they say (a field of a stream outside `FROM`, an element beyond what
`FROM` supplies), the first dump-file name of a
`DO DUMP ... RETENTION` rule (retractordb #379) and the IPC rework of
retractordb #599 to #607. What carries the paper's products over to it:

- the backward-compatibility check of the corpus (`paper-arXiv/measurment-tool/
  check_backward_corpus_compatibility.sh`, private like the paper) run on
  `e389edd3` against `40c28dbe` reports no unaccepted divergence in any of its
  seven groups: 682 plans (3 accepted divergences, 33 rejected by both
  engines, with the reasons in retractordb #593), 67 runs, 48 artifact trees,
  the 13 bridge cases of G3 evaluated as in G3b, both seeds of K24e and of K24f
  byte for byte, and `fig:qrs`. The engine under test runs each plan after the
  migration to the current syntax, and for each of the 224 plans that the
  migration changes the result is byte-identical to its copy in `rdb-experiment`
  `current/` (§1);
- the full analytic run on a fresh workspace at these pins regenerated eight
  groups out of eight, `fig:qrs` included, with its QRS complexes still at
  `x=122` and `x=365`;
- the proof mode of `REPRODUCE.md` §6: `proof_drift` and `ut_proofOracle` pass,
  and the engine-level coverage of the theorems is 40 of 40 (`MAP.md`,
  *Formal proofs*).

The pin was bumped on 2026-09-13 from
`8aa4ee2f18a003fcf55db8a4f810c720094e1b1a`, to bring the Lean 4 formalization
(`math_proofs/`) and its engine oracle (`ut_proofOracle`, `proof_drift`) into
the snapshot — see `REPRODUCE.md` §6. **This bump also moves the engine**:
eleven commits separate the two revisions, among them the multi-server bus
(issue 238), expression type inference (issue 240), a compiler fix for a loop in
the plan, and a fix in the file accessor group.

The full analytic run of 2026-09-13, from a fresh checkout at the new pin,
regenerated eight groups out of eight, and every product with a stored copy
matched it: seven byte for byte, the G3 report modulo its generation timestamp.
One pinned value changed, and not because of the engine. The `fig:qrs` peaks
moved from `x=128`/`x=371` to `x=122`/`x=365`. The engine computes the same
values — all three series of the frame are identical to the old ones shifted by
six records — but the old client lost the rows computed between its `get` and
its later `show` subscription, six of them here, so the old frame ended six
records late. That client fix was made because parallel integration tests
failed on starved CI containers; locally the loss was stable, which is why it
passed unnoticed. The new positions held in 13 runs out of 13, three of them
pinned to one loaded CPU core. The frame now really is records `[1271,1670]`.

The same run exposed a defect in `bin/reproduce_analytic.sh` and it was fixed
with the bump: groups were called inside an `if`, where bash ignores errexit,
so a failed step anywhere but on a group's last line was recorded as `OK`. The
`ecg` group printed `ERROR` for the stale peaks and still passed. Each group now
runs in a subshell with errexit in force; a deliberate failure in the middle of
a group, and the stale peak window, both turn the run red.

The previous bump, on 2026-09-02 from
`6dec187e6b0cc66d119d4d9a9dc384e93adf6839`, **did move the engine** too. The earlier bump of 2026-08-23 could be justified by an object
identity of the `src/` tree; this one cannot, and pretending otherwise would be
the more dangerous of the two options. Twenty-one commits separate the two
revisions, and they carry real functional work: a new stream grammar (issue
236), AGSE and array-propagation fixes, window aggregates in `SELECT`, an IPC
rework, and two changes made for the reviewer's sake — the withdrawal of the
`.meta` creation timestamp and the removal of Polish text from the engine's
runtime messages.

The consequence is stated rather than hidden: **the analytic products were
re-derived on the new pin, not carried over.** The full run of 2026-09-02
regenerated eight groups out of eight; seven of them were compared against the
copies stored in git and matched. The eighth, `ecg`, has no stored copy to
compare against — it renders a figure, and what is checked instead is the pinned
window: the frame still held 400 samples with QRS complexes at `x=128` and
`x=371` (positions superseded on 2026-09-13, see above). That run is recorded in [`MIRROR_TRIAL.md`](MIRROR_TRIAL.md), *Second
trial*. Where a product depends on the engine, it was recomputed; where it
depends only on frozen campaign data, the data did not move.

One thing the bump does change for a reader of §5 in `REPRODUCE.md`: from this
pin onward the `.meta` header is a reserved field written as zero, so a
reproduction on the pinned engine yields artifacts that are bit-for-bit
repeatable over their whole length. The campaigns of §2.2 were measured before
that change and their records keep the older behaviour.

### 2.2. The revisions on which the historical campaigns were run

| Engine tag | Engine measured | Experiment tag | Experiment | Artifact in the paper |
|---|---|---|---|---|
| `campaign/K6c-W2-W7` | `e1e5181141f96965da4a092f7e7191f8cb0b2748` | `campaign/K6c` | `f4483ef20c3bb3b6936f96709a593d1922943ada` | `tab:k6-primary`, W2–W7 |
| `campaign/K6c-W8-W9` | `1bb2d2ce8bec35cd0ab46d168249b706ccbaf303` | `campaign/K6c` | `f4483ef20c3bb3b6936f96709a593d1922943ada` | `tab:k6-primary`, W8–W9 |
| `campaign/K18` | `bc37186ac87cb944d76cf74c7be92706a4a3a87f` | `campaign/K18` | `e1e38ebe650d4c2752b98e78b463f93fe81b3d0e` | throughput, latency, replay stability |
| `campaign/K22v5` | `dd733e3792fbcd5727db244b802610a6d710b8dc` | `campaign/K22v5` | `0390a8910d72ecaa80772f3fd31a5f18a05369aa` | `tab:k22-constructs` |
| `campaign/H9-K26v3` | `856ee54b0f4ab450a6b61e3c08e045f404a79488` | `campaign/H9-K26v3` | `81bf4bea00efb922678862c90462fb3c0dfe5fda` | `tab:h9-primary` |
| `campaign/H10-K24d` | `34db1a291fff686d63402270722edf9c772bd4b6` | `campaign/H10-K24d` | `15ee150a779e5374248f8172d197b976d604416d` | superseded by K24e |
| `campaign/H10-K24e` | `e2a61ffff77f0ec393aded2c220379db1564af44` | `campaign/H10-K24e` | `a9d5e18e75ef7cf5dd8a63619f469517e13aa4af` | `tab:tail-exactness` |
| `campaign/H10-K24f` | `098e531e83d1f0b706561c1cb63672697a05ad34` | `campaign/H10-K24f` | `4ba28803c872370f2246f756f70e20d3f65179f3` | complements `tab:tail-exactness` — record-window class |

K24f needs no §2.4-style exception: it was measured on a commit reachable on
`master`, because the branch was merged first and the campaign run afterwards.
The "Engine measured" field and the reachable commit are the same SHA.

One caveat applies to reproducing K24f and to nothing else in this table. The
campaign proper — both seeds, the decision procedure run once per seed — was
measured on `098e531e…` exactly as recorded. The **mapping-gate level** was run
twice: its first run hit a defect in the apparatus's own run sizing (the horizon
ignored the accumulated logical origin, and the slot budget was confused with
ticks of the fastest stream), which surfaced as three content divergences on
plans with chained `>N`. The sizing was repaired and the level re-run, with the
human's explicit decision recorded in the campaign's `STOP.md`. A reproducer who
checks out `098e531e…` therefore gets the **pre-repair** mapping gate and will
reproduce those three divergences; the repaired apparatus is in the experiment
repository at `results_20260912_K24f/apparatus/` and in `retractordb` at
`2e9ab7d91c5528d706ac703ebd891f03a8dfd59f`. Nothing else in K24f is affected: the
corpus, the event model, the replica, the mutant set and both verdicts come from
the pinned apparatus and were not re-run.

The K24e engine tag points at the reachable commit
`ef18105701158db9986d57fd74defdda72920871`, whose `src/` tree is object-identical
to the measured `e2a61ffff77f0ec393aded2c220379db1564af44` — see §2.4. In the
table the "Engine measured" field preserves the actual provenance.

### 2.3. The three roles of the K22v5 revisions

The K22 revisions are not competing candidates for one field:

| Role | `rdb-experiment` SHA | Evidence |
|---|---|---|
| apparatus and corpus freeze | `3366f1379803f1d46db25c515b9964621372d52f` | `results_20260801_K22v5/manifest.md` |
| campaign verdict | `a9af1320c5679faf7f3746c82c3b500d65eb1541` | the commit adding the report, the results and the evidence package |
| the complete set with post-hoc analysis, and the campaign tag | `0390a8910d72ecaa80772f3fd31a5f18a05369aa` | `campaign/K22v5` |

Checking out the historical campaign uses the last revision, because it contains
the freeze, the verdict and the post-hoc analysis. The manifest preserves all
three roles.

### 2.4. The K24e exception — reachable tag versus actual measurement revision

The K24e campaign was run on `e2a61ffff77f0ec393aded2c220379db1564af44`. After a
squash merge the reachable tag was moved to
`ef18105701158db9986d57fd74defdda72920871`. The engine code tree is
object-identical:

```text
e2a61ffff77f0ec393aded2c220379db1564af44:src
  == ef18105701158db9986d57fd74defdda72920871:src
  == 5ddad0fc7d56fb9b468d31905a6689e9896ddb39
```

The metadata of the deleted revision is preserved in
`paper-arXiv/<paper>/k9b/e2a61ff-provenance.txt`. The differences against the squash
concern tests, not the `src/` tree.

## 3. Provenance of the paper's tables and figures

| Artifact | Campaign | Directory in `rdb-experiment` | Measurement revision |
|---|---|---|---|
| `tab:operators` | definitional | — | not applicable |
| `tab:repr` | structural | `results_20260725/` | historical oracle, no timing measurement |
| `tab:gap` | K8 survey | `paper-arXiv/<paper>/related_work_k8.md` | not applicable |
| `tab:tail-exactness` | K24e | `results_20260818_K24e/` | `e2a61ffff77f0ec393aded2c220379db1564af44` |
| `tab:k22-constructs` | K22v5 | `results_20260801_K22v5/` | `campaign/K22v5` and the roles in §2.3 |
| `tab:k6-primary` | K6c | `results_20260730_K6c/` | `campaign/K6c-W2-W7`, `campaign/K6c-W8-W9` |
| `tab:h9-primary` | K26v3 | `results_20260814_K26v3/` | `campaign/H9-K26v3` |
| `fig:arch` | diagram | — | not applicable |
| `fig:qrs` | ECG pipeline | `retractordb/examples/ecg/rec205` | regenerated 2026-11-11 on the pinned `16c516f9…`, peaks at `x=122` / `x=365` as on `e389edd3…` and `40c28dbe…`; window pinned by `-m 1671` |

Numbers carried into the text outside the tables: 75,548 cases / 143,065,922
positions (K2/G3, `results_20260726_G3/`, `results/equivalence.json`, key
`totals`), 468,220 difference phases + 2,239,488 AGSE phases (K19,
`results_20260728_K19/`), **13 engine identity checks** (K2/G3, the oracle-to-
engine bridge, `results/engine.json`, key `cases`), and the plan and observation
counts from K24e (10,010 plans, 35,835 node observations in sample, 35,703 out
of sample).

The 360 Hz timing anchor, which the paper calls the current-revision anchor (E1, queue-emission latency and the share of its maximum in the slot budget, replay and round-trip exactness), comes since 2026-11-11 from R618 K18c (`results_20261111_R618_K18c/`, engine pin `16c516f9`, experiment `6720ed2`): E1 median 851.6 us, queue-emission maximum 1351.5 us, 48.7% of the 2777.8 us slot. On the engine pin `758be53b` it was re-measured on 2026-11-22 as R631 K18d (`results_20261122_R631_K18d/`, experiment `b3ca436`): E1 median 870.6 us, queue-emission maximum 1372.4 us, 49.4% of the slot. On the engine pin `7e5659f4` it was re-measured on 2026-11-24 as R648 K18e (`results_20261124_R648_K18e/`, experiment `0517298`): E1 median 864.4 us, queue-emission maximum 1363.7 us, 49.1% of the slot. On the engine pin `a11f1a1d` it was not re-measured (retractordb #651, decision of 2026-11-28), and R648 K18e is its anchor as well: the anchor measures the slot loop and the emission (`src/retractor/lib/executor_rt.cpp`, `executorsm*.cpp`) on the K18 plan, none of that code changes between `7e5659f4` and `a11f1a1d` (`executorsm.hpp` only in a comment), and the `artifacts` group of R651 (§2.1), which replays K18, finds its plan and artifacts byte-identical. On the engine pin `1559413f` it was not re-measured either (decision of 2026-12-05), and R648 K18e stays its anchor: between `a11f1a1d` and `1559413f` the slot loop and the emission change only for a `LOOP` declaration under `--until-eof`, the K18 plan declares no `LOOP`, and its one `xqry` client (`sink=null`) passes through none of the changed `xqry` code, which is the gnuplot output and the verdict after a silence. On the engine pin `0a465708` it was not re-measured either (retractordb #664, decision of 2026-12-06): no file of `src/` changes between `1559413f` and `0a465708`. On the engine pin `806a2cce` it was not re-measured either (retractordb #678, 2026-12-13): the slot loop (`executor_rt.cpp`, `executorsm*.cpp`) does not change between `0a465708` and `806a2cce`, and `src/retractor/lib/compiler.cpp` changes only the key comparison in `shareEquivalentSelectComputations()`, leaving the K18 plan unchanged. The submitted paper text at the pins `artifact/656`, `artifact/656b`, `artifact/656c`, `artifact/659`, `artifact/677`, `artifact/677b`, `artifact/677c`, `artifact/678`, `artifact/666`, `artifact/666b` and `artifact/666c` no longer quotes the anchor (its paragraph *Scale of the measured point* left the 10 pt version, retractordb #656); the full versions `main-debs.tex` and `main-debs-pl.tex` at that pin, and the submitted text up to `artifact/651b`, cite R618 K18c. From 2026-11-07 it came from R593 K18b (`results_20261107_R593_K18b/`, engine `e389edd3`: E1 median 916.4 us, queue-emission maximum 1426.1 us, 51.3%), and before that from R593 K18 (`results_20261104_R593_K18/`, engine `dfcc42d2`); K18 (`results_20260728_K18/`, `bc37186`) stays the historical campaign result of §2.2.

Until 2026-08-20 those 13 checks were attributed, in the plan and in this
manifest, to K18. The attribution was wrong: what K18 contributes to that
sentence of the paper is **deterministic artifacts** (67 files compared across
two replay runs, plus six round-trip checks,
`results_20260728_K18/exactness/`), not identity checks. The number 13 itself is
correct and does not change — what changes is its source (finding K9b-F4).

The 13 bridge checks were recorded on an engine that still charged a time shift with the whole tail of its producer (`results/engine.json`: `5c3f32ad` with uncommitted changes). Since `fcc5a444` (2026-08-07) the factored form `(A#B)>L` carries a tail shorter by exactly `min(W, L) >= 1` than the blocked form `(A>i)#(B>k)`; Corollary `cor:shift-tail-gap` of the long version of the paper (`<paper>/`) states it and the Lean theorem `causal_shift_matching_declared` proves it. Re-running the frozen `engine_check.py` against the pinned engine therefore reports 0/13 although the value part agrees in every case: the apparatus reads only `tail=` (the plan prints `origin=` and `tail=` separately since `5f310515`) and expects the three forms to carry equal tails. `bin/reproduce_analytic.sh` reads the stored `engine.json` and is not affected. The corrected bridge is `results_20261002_G3b/` in `rdb-experiment` at `7584a58b20073b1495dfe7357a4d2169e86f9d5f`, the experiment pin from 2026-10-02 to 2026-11-07. It reuses `run_case` from the frozen directory and takes the expected tail of each form from the K24 event model, checked against the theorem; it passes 13/13 on `40c28dbe`, the engine pin of that time, while `fcc5a444^` fails it 0/13 on the tail alone (retractordb #353). The compatibility check of 2026-11-07 (§2.1) evaluates the same 13 cases on the engine pin `e389edd3` without divergence from `40c28dbe`.

## 4. Raw archives

There are 29 index files. The 16 of the paper's campaigns describe the 18 archives
below, because the K26v3 P8 index covers three separate families. **A clone
carries all 18** — seventeen as files, the eighteenth (`study_06_W8`) in four
parts. The other 13 belong to work done after the paper's campaigns (§4.3).

The "content bytes" column is the sum of the index entries' sizes, "archive
bytes" is the actual size of the compressed file, and "in git" says whether
`git clone` brings that item — because that is the only question an outsider
cares about.

| Archive | Entries | Content bytes | Archive bytes | in git | Archive SHA-256 |
|---|---:|---:|---:|:---:|---|
| `results_20260728_K4/results/raw.tar.gz` | 820 | 405526 | 65666 | yes | `407cb32400c57fdc7c9f969821de134062120bce57399ac051c6162618d79968` |
| `results_20260729_K5/results/raw.tar.gz` | 2701 | 1233361 | 85273 | yes | `975af64bc94cef2949fdfbc442866c8486deadc9acfee7bde840e35ecea99460` |
| `results_20260729_K5_rerun/results/raw.tar.gz` | 4213 | 3555141 | 194945 | yes | `cd20f8d38984ac4164a9b45a4aee601441271215ff223785b0790d2df59503dd` |
| `results_20260729_hygiene/results/raw.tar.gz` | 813 | 518514 | 139161 | yes | `340872b0f338bd92bb2ae204456eefd308b85b3047002353fc48f96ba9aeec9b` |
| `results_20260730_K6b/ablation/study_01_W2/raw.tar.gz` | 1440 | 17596571 | 8062371 | yes | `8bc8b52bda07c3e29b5e341b163587069002139fa3751c3dd81dc30d60e6e0e7` |
| `results_20260730_K6c/ablation/study_01_W2/raw.tar.gz` | 1440 | 20778051 | 9537281 | yes | `3380390d2af43c768387f0da7e8d0f0f5dfceaaa7563201c382339b04baf92ee` |
| `results_20260730_K6c/ablation/study_02_W3/raw.tar.gz` | 960 | 16516075 | 7593722 | yes | `105c211b951f06a429591a95273c2e85f08c2dc305bedf49459bc5392cd63618` |
| `results_20260730_K6c/ablation/study_03_W4/raw.tar.gz` | 960 | 11321161 | 5066701 | yes | `841a882a3dec0a83dde685ae19dd3d7996e81673b08de5cd16de012766c2d401` |
| `results_20260730_K6c/ablation/study_04_W5/raw.tar.gz` | 480 | 7323997 | 3259508 | yes | `ce46589c8c850d9eb0a538e63c93bd6bf1f27ed7453b1c6d2394b95ce99023ed` |
| `results_20260730_K6c/ablation/study_05_W7/raw.tar.gz` | 480 | 5977472 | 2712636 | yes | `3d6bf640c7a0ddbe4bb32f87dcb084cabebbf5efa119352473ba5621d684dec4` |
| `results_20260730_K6c/ablation/study_06_W8/results_20260730_K6c_study_06_W8_raw.tar.gz` | 1080 | 642032935 | 162167985 | in parts | `03f503fee2504ef46d8d5f367807442be28593f8081a487911475726609d4e51` |
| `results_20260730_K6c/ablation/study_07_W9/results_20260730_K6c_study_07_W9_raw.tar.gz` | 960 | 154719433 | 8945852 | yes | `0f0b504a0dd3f50f12ae4ef5bd60e90c2e2702215388fd84d6dc54ee06055280` |
| `results_20260730_hygiene/results/raw.tar.gz` | 813 | 533667 | 140821 | yes | `b582f33356f73bf0a4e2f200733d5cc0c8a5bd2cac2c5367f61c61db290695b5` |
| `results_20260731_hygiene/results/raw.tar.gz` | 1370 | 607518 | 163996 | yes | `42bc80319943ad697dede45e1cab78b4b9fb9ff94c0671ed66217872ca54b50f` |
| `results_20260731_hygiene220/results/raw.tar.gz` | 1371 | 623740 | 167437 | yes | `6993a2877741d65e480167a7068370b06416dee278c00f4f156c4232a205963c` |
| `artifacts/K26v3/k26v3_archives/K26v3-P8-F9-R1.tar.gz` | 27432 | — | 37667672 | yes | `8c4ac248eb8e5f91f35ca90ce61f1f3ff10eef7db58042ab62238cd349b256a3` |
| `artifacts/K26v3/k26v3_archives/K26v3-P8-F9-R2.tar.gz` | 26788 | — | 20536480 | yes | `62b065a89e82126c08f2a973195e10688bd1adfcbdb2840d5f57ea22248c0db7` |
| `artifacts/K26v3/k26v3_archives/K26v3-P8-F9-X.tar.gz` | 34298 | — | 38023659 | yes | `3deb300733f3662dd042ca0109eb73aa696c4eb5da7d8b3b62745735c94c2e04` |

The external deposit's URL/DOI remains `TBA` under decision D-2 — but it is no
longer a condition of access to the data, because the data are in the repository.

### 4.1. What changed on 2026-08-23

**Three archives previously considered absent were found** on the desktop
machine, as conjectured in the note of 2026-08-19: `study_06_W8`, `study_07_W9`
and `hygiene220`. Their mere presence was not taken as proof. For each one,
**every entry** of the `raw.index.tsv` index — path, size and SHA-256 — was
compared against the stream read out of the archive:

| Archive | Index entries | Files in archive | Mismatched | Not in index |
|---|---:|---:|---:|---:|
| `study_06_W8` | 1080 | 1080 | 0 | 0 |
| `study_07_W9` | 960 | 960 | 0 | 0 |
| `hygiene220` | 1371 | 1371 | 0 | 0 |

### 4.2. Why they went into the repository rather than into a footnote

The recovery revealed that the state found was **mixed, not consistent**. The
policy of 2026-07-31 directed every `*raw.tar.gz` outside git, but `.gitignore`
does not stop tracking what was already tracked — fifteen archives predating
that date never left the repository. A clone therefore carried 15 of the 18
items, and about the other three said only that they existed somewhere on one
machine.

The version of the manifest before this correction recorded them as "present",
which passed on the author's disk and **failed on every fresh clone** — exactly
the class of error of K9b-F5: a gate nobody ran from someone else's directory.

The decision of 2026-08-23 levels the state the other way: the three items enter
the repository (`rdb-experiment` commit `b713e1d`). `study_07_W9` (8.5 MiB) and
`hygiene220` (0.1 MiB) fit within GitHub's limits and enter directly.
`study_06_W8` (154.6 MiB) exceeds the hard 100 MB per-file limit, so it enters in
**four 45 MiB parts** alongside a `.parts.tsv` index carrying the SHA-256 of the
whole and of each part.

```bash
# reassemble the whole from the tracked parts, with verification
rdb-experiment/lib/raw_parts.sh join \
  results_20260730_K6c/ablation/study_06_W8/results_20260730_K6c_study_06_W8_raw.tar.gz
```

The assembled W8 whole deliberately stays outside git: assemblable, not stored
twice. The cost of that decision is permanent and accepted — `.git` grows by
~171 MB that gzip does not delta-compress, and every clone pulls it.

Silence is still not treated as availability. `bin/verify_pins.sh snapshot`
checks seventeen archives by checksum, the four W8 parts by checksum and size,
the presence of the parts index, and the assembled whole only if it is on disk —
without it the script prints `SKIP` with the recipe, never an error.

### 4.3. Campaigns after the paper's (experiment pin of 2026-11-07)

The experiment pin `5cc7b0a` adds campaigns run after those the paper reports: the control replication R593 of retractordb #593 on engine `dfcc42d2` (`results_20261103_R593_*`, `results_20261104_R593_*`) and the measurements R376, R376b, R600 and R603 to R607 of retractordb #376, #600, #603 and #607. No claim of the paper rests on them, and the "18 of 18" of §4 and §5 counts the paper's campaigns only. They add 12 index files and 15 archives. The pin `84fee50` of the second move that day adds `current/` and R593 K18b (§1), neither of which has an index or an archive, so the inventory below is unchanged. The experiment pin `ff5a116` (§1) adds the diagnosis of retractordb #623 (`results_20261116_issue623_step1/`): a retrospective phase analysis of the three K26v3 P8 archives, read without modification, showing that R1 raises the median compute time per slot at `Q=1` and `Q=2` by moving substrate writes between slots, not by adding work over the full period. The paper's statement of that effect takes its numbers from it. It adds one index file and no archive.

Nine of the archives are in git, and `bin/verify_pins.sh snapshot` checks them by checksum together with the 18 above. The three R593 P8 archives have no `raw.index.tsv`; as for K26v3, their checksums are listed in `artifacts/R593/archives/archive-index.tsv`.

| Archive | Entries | Content bytes | Archive bytes | in git | Archive SHA-256 |
|---|---:|---:|---:|:---:|---|
| `artifacts/R593/k6c_raw/results_20261103_R593_K6c_study_01_W2_raw.tar.gz` | 1440 | 20765445 | 9531754 | yes | `63ab410a5fa29835b50371e589628cc5e11eac03ada0d4ee73c872b61655157b` |
| `artifacts/R593/k6c_raw/results_20261103_R593_K6c_study_02_W3_raw.tar.gz` | 960 | 16481333 | 7593644 | yes | `f8c56f9517071ba34c478b3d4f31a69347921f9f545ea0d86988ca9433766a3c` |
| `artifacts/R593/k6c_raw/results_20261103_R593_K6c_study_03_W4_raw.tar.gz` | 960 | 11355379 | 5079868 | yes | `0ecf1483fcbf7a8958d6250907d69a283d7451c47e7a71b452a763d6e4c53147` |
| `artifacts/R593/k6c_raw/results_20261103_R593_K6c_study_04_W5_raw.tar.gz` | 480 | 7324027 | 3268506 | yes | `6d6a61f3de44a62ab4d9dbe3d0b35543ad8054cd32bf4572de76b76d88a2140e` |
| `artifacts/R593/k6c_raw/results_20261103_R593_K6c_study_05_W7_raw.tar.gz` | 480 | 5973861 | 2716627 | yes | `2c57044ced18634c5a8d94f0b790d9d0772db227f15888f6d4d2bd05ac987c29` |
| `artifacts/R593/k6c_raw/results_20261103_R593_K6c_study_07_W9_raw.tar.gz` | 960 | 154684095 | 8932146 | yes | `4fc39014f431fc22872b8791d64e8241a41b1fbebd7b44c136005a18627fe06b` |
| `artifacts/R593/archives/R593-P8-F9-R1.tar.gz` | — | — | 6449351 | yes | `45ac63dcb0a1e96799368c93320dee53c1268ac37d0653e147c4f57408393d63` |
| `artifacts/R593/archives/R593-P8-F9-R2.tar.gz` | — | — | 3554104 | yes | `2bdd80f2759e7b81122d857adf15737b6d1822b107322a8044e109fea946db98` |
| `artifacts/R593/archives/R593-P8-F9-X.tar.gz` | — | — | 6554315 | yes | `39892a02c964f4f9d189a50c848c2503316624a5dfa44a667a30c321ece700bc` |

Seven indexed archives are **not** in the repository, by decision rather than by loss, so they are not on the `MISSING` list of `verify_pins.sh`. A clone carries their indexes, which name every file with its size and SHA-256, but not the data.

| Index | Entries | Content bytes | Where the archive is |
|---|---:|---:|---|
| `results_20261103_R593_K6c/ablation/study_06_W8/raw.index.tsv` | 1080 | 641344866 | author's host; 161836474 bytes, SHA-256 `491466c8308b00d2840c6dc325a9c4ffbfa4377ae03fe4823ad6a3b252d178a4` (`artifacts/R593/k6c_raw/raw.sha256`) |
| `results_20261104_R376/results_20261104_R376_raw.index.tsv` | 648 | 134928785 | outside the repository |
| `results_20261107_R376b/results_20261107_R376b_raw.index.tsv` | 108 | 126838375 | outside the repository |
| `results_20261104_R600/results_20261104_R600_raw.index.tsv` | 540 | 138951583 | outside the repository |
| `results_20261105_R603/results_20261105_R603_raw.index.tsv` | 216 | 259280281 | outside the repository |
| `results_20261105_R603C/results_20261105_R603C_raw.index.tsv` | 540 | 140862842 | outside the repository |
| `results_20261116_issue623_step1/raw.index.tsv` | 2077 | 39774594 | outside the repository |

The R593 W8 archive exceeds GitHub's 100 MB per-file limit and, unlike the paper's W8, was not split into parts (decision of 2026-11-04, `rdb-experiment` `artifacts/README.md`). The R376, R376b, R600, R603 and R603C campaigns ran on a use-case corpus that is not yet published; their READMEs say so, and only the index of checksums is in the repository.

## 5. Known limits of this package

1. `fig:qrs` is the only item in §3 that requires a working engine, so
   `bin/reproduce_analytic.sh` reproduces it only when given `--xretractor` and
   `--xqry`; without them it reports `SKIP` together with the recipe. The window
   is pinned by the limit `-m 1671` (samples `[1271,1670]`, peaks at `x=122` and
   `x=365`) — see `REPRODUCE.md` §3.
2. All 18 raw archives are present, verified entry by entry and **in the
   repository** (2026-08-23) — see §4. A clone carries seventeen as files and the
   eighteenth in four parts; `lib/raw_parts.sh join` restores it byte for byte.
   The external deposit (D-2) has ceased to be a condition of access to the data.
3. Measurement mode does not promise identical timings. It checks the platform
   and the provenance before starting and **runs nothing**: starting a multi-day
   run is a separate, deliberate command issued to the measurement machine.
4. Run autonomy (W-1) is **verified empirically, 2026-08-23**, on the `pi400`
   measurement machine (`6.8.0-2049-raspi-realtime`), with the control channel
   actually cut — see `bin/w1_trial/README.md` and the evidence in `tables/w1/`.
   The limit that remains: what was checked is the **autonomy apparatus**, not a
   three-day K26v3 run. A trial segment lasts ~76 s, so the trial says that the
   chain survives reboots and an absent host, not that a particular campaign will
   fit inside the thermal window.
5. The DOI is not yet assigned — decision D-2: after the paper is accepted, before
   its camera-ready version. During double-blind review the anonymous mirrors serve
   instead, since a public archival record names the author.
6. `paper-arXiv` is pinned but **unreachable for an outsider** and will stay so
   until review (D-6). There is one practical consequence: you cannot check
   whether the pinned revision of the paper corresponds to the one you are
   reading. Everything that serves the reproduction of results is public.
7. Two campaigns carry apparatus tied to the place and moment of measurement,
   which `bin/reproduce_analytic.sh` works around explicitly rather than
   silently:
   * K22v5 — `analyze.py` calls `freeze_check.sh`, a **measurement provenance**
     gate (branch `experiment/20260801_K22`, `retractordb` at `dd733e3`, two
     binaries by SHA-256). After the branch was merged the gate can no longer
     pass, and it is not needed to re-derive the table from the data. The
     provenance of analytic mode is attested by `bin/verify_pins.sh`.
   * K22v5 — `manual_hits_review.csv` stores **absolute paths** from the moment
     of the review, so `verify_hits()` passes only under
     `/home/michal/github/rdb-experiment`. `bin/analytic_k22v5.py` repeats that
     gate on paths relative to the repository root: it checks the same thing
     (every hit reviewed and confirmed) without depending on one directory
     layout (finding K9b-F3).
8. The Lean proofs are **not built by CI**. What CI checks, through
   `proof_drift`, is that the engine oracle tables are not older than the files
   they were computed from: the proofs, the generator `OracleMain.lean` and the
   three version pins. Whether the proofs compile at the pinned revision is
   answered only by proof mode (`REPRODUCE.md` §6), which needs about 7 GB for
   Mathlib. And the engine is compared with the proved model on a bounded
   parameter grid: a green `ut_proofOracle` says the implementation agrees with
   the model there, not that the implementation is proved.
9. The analytic path from the reviewer mirror (`bash bin/review.sh`, `REPRODUCE.md` §3) has limits of its own:
   * It reads the archive of `retractordb-artifact` and single files of `retractordb-experiment`, nothing else. The engine and documentation mirrors and the raw archives of §4 are outside it; their bytes are checked by `RDB_MIRROR=1 bin/verify_pins.sh snapshot` (`REVIEW_MIRROR.md`, step 4).
   * It checks every input it reads, one file at a time, against its blob at the pin. That attests the inputs, not the identity of the whole tree: a file the analytic path does not read is not looked at. `INPUTS.tsv` lists the inputs; at the current experiment pin they are 83 (79 `exact`, 2 `gz`, 2 `masked`).
   * A `masked` input is one the mirror rewrites because it carries identifying terms or links; at the current pin, the G3 `engine.json` and the K22v5 `manual_hits_review.csv` of item 7. Its redacted lines escape the check: what is verified is the number of lines and the SHA-256 of the lines without `XXXX`. `bin/make_inputs.sh` established that the regenerated products do not depend on the redacted lines, by running `bin/review.sh` on a simulated mirror before the list was accepted.
   * The `ecg` group (`fig:qrs`) is always `SKIP` on this path, because it needs the engine's example data and a built engine; see item 1.
   * It has passed against the live experiment mirror with the inputs of the current pin, and on 2026-11-08 from the archive of the re-pointed `retractordb-artifact` mirror alone (`MIRROR_TRIAL.md`, *Seventh trial*).
   * It measures nothing; item 10 is the path that measures again.
10. Remeasurement from prebuilt bundles (`bash bin/review.sh --remeasure`, `REPRODUCE.md` §3, §7 here) has limits of its own:
   * It covers the deterministic quantities only: LOGICAL write bytes per public record, the WORK counter, substrate counts and R1/R2 over the Q grid, the H9 gates without Flink and the reduction at Q=8, the H9 plan dumps, tail accounting on 10 010 plans with two seeds each for K24e and K24f, and the ECG traffic ratio. Timing is not measured.
   * The Flink side of H9 is not run. Its rows of `mechanism.tsv` and the `oracle_values` gate come from the stored record (`results_20260814_K26v3`); repeating them needs a JDK and a Flink image of several hundred MB.
   * The bundles' provenance is declared, not proved: their SHA-256 in §7 shows which binaries ran, and only a build from the pinned sources shows what they were built from.
   * The engine example data of the `ecg` group come from the engine mirror and the expected values are pinned in `bin/reproduce_remeasure.sh`, because the measurement for the paper is not in `rdb-experiment`.
   * The H9 gate `corpus_validity` asks git for the engine revision; the driver answers with the engine pin once the bundles have been checked against §7, and runs the apparatus otherwise unchanged.
   * `--workspace` needs a clone of `rdb-binaries` at its pin beside the clones of `bin/checkout.sh`, which does not make it.
   * It has passed on 2026-11-08 against a simulated mirror of the pins, with a `PATH` without git, a compiler or cmake, on x86_64 (`bin/make_inputs.sh --remeasure`) and on aarch64 (the pi400, from the same copy of the inputs), with the same 14 `COUNT` lines; and on 2026-11-09 from the re-pointed mirrors alone, from the ZIP of `retractordb-artifact` with the bundles from `retractordb-binaries`, on both platforms with the same 14 `COUNT` lines (*Eighth trial* of `MIRROR_TRIAL.md`).

## 6. Literature-review protocol

The positioning in the paper's Related Work section rests on a targeted
literature review, and the paper refers here for its full protocol:
[`LITERATURE_PROTOCOL.md`](LITERATURE_PROTOCOL.md). It records the review
questions and the two-part decision tests, the inclusion and exclusion criteria
with the recorded exclusions, every search route with its date, instrument and
counts (coverage end date 2026-08-25), the nearest-work matrices, including the
21 entries of the two-part test on the sharing axis, and the limits of the
review. Section 1 of that file maps each statement of the paper's paragraph on
the scope of the search to the section that records it.

The protocol is a record of searches, not of measurements, so no pin of this
manifest covers it and no reproduction mode reads it. The candidate works it
names are cited by bibliographic data; their files are not part of any pinned
repository.

## 7. Prebuilt engine bundles

`bash bin/review.sh --remeasure` (`REPRODUCE.md` §3, *Without a compiler: remeasuring the deterministic quantities*) measures the deterministic quantities of the paper again with engine binaries that were built in advance, so the reviewer needs neither git nor a compiler. The binaries are kept in `rdb-binaries` (§1) and reach the reviewer through its mirror `retractordb-binaries`, which serves binary files byte for byte.

Each bundle is one profile of the H9 campaign (`rdb-experiment/results_20261103_R593_H9/profiles.tsv`) on one architecture. It holds `bin/xretractor`, `bin/xqry`, `bin/xtrdb`, the `--build-info` and `--help` identity of each (`build-info.txt`) and the build record (`BUILD.txt`). `bin/build_bundle.sh` built them from the engine pin of §1 in Release with `RDB_BENCH_PROBE=ON` and the profile's `RDB_OPT_*` switches, inside the image of `packaging/portable/Dockerfile` of that revision: Debian 13, GCC 14.2.0, glibc 2.41, CMake 4.4.3, Conan 2.32.0; the image and base-image digests are in `BUILD.txt`. The aarch64 bundles were built on the same host under qemu emulation. `xqry` and `xtrdb` are built once per architecture, in the DEFAULT profile, and are the same two files in every bundle of that architecture: the `RDB_OPT_*` switches are compile definitions of the retractor target only. A machine that runs the bundles needs Linux with glibc 2.38 or later and the libstdc++ of GCC 14 or later (`GLIBCXX_3.4.32`); Debian 13 and Ubuntu 24.04 have both.

| Archive | Profile | Architecture | SHA-256 |
|---|---|---|---|
| `rdb-806a2cce2447-h9-DEFAULT-linux-aarch64.tar.gz` | DEFAULT | aarch64 | `9681c15265197d0de72c9520bf99644e573119c95d8e40287a2aa128537a9883` |
| `rdb-806a2cce2447-h9-NO_R2_CANON-linux-aarch64.tar.gz` | NO_R2_CANON | aarch64 | `d762144d06f926de762be6acd7e8489f04eb5418631d6edfede889f7ff6929ec` |
| `rdb-806a2cce2447-h9-NO_R1_FACTOR-linux-aarch64.tar.gz` | NO_R1_FACTOR | aarch64 | `417513dbeeaaf53cc742b5b3286b3630b334fa86137c6aad3351a8fe98038d1d` |
| `rdb-806a2cce2447-h9-NO_R1_NO_R2-linux-aarch64.tar.gz` | NO_R1_NO_R2 | aarch64 | `96314482a4b18d7a99369bc9a1144f461746efc2ae9edf175b387e5a1e20c7de` |
| `rdb-806a2cce2447-h9-DEFAULT-linux-x86_64.tar.gz` | DEFAULT | x86_64 | `a051dc3466fc26bb784340be8bc4224061465fc47a69503e8909dcb8bb04344b` |
| `rdb-806a2cce2447-h9-NO_R2_CANON-linux-x86_64.tar.gz` | NO_R2_CANON | x86_64 | `0887907ed79c992b643f4667e2efad6b0c1c1c2ed5679e570e186631c70fbcb4` |
| `rdb-806a2cce2447-h9-NO_R1_FACTOR-linux-x86_64.tar.gz` | NO_R1_FACTOR | x86_64 | `1cd065cecf4c272c919f56c5e5ebe70fa96d56851b4c3916915fbca8ab7f8510` |
| `rdb-806a2cce2447-h9-NO_R1_NO_R2-linux-x86_64.tar.gz` | NO_R1_NO_R2 | x86_64 | `8cb665dfb321c442d26724d81891acf96edff06ae7fa0517cf40aecd606a1a8b` |

The archives sit in `rdb-binaries` under the directory named by the full engine SHA, with `SHA256SUMS` and each bundle's `build-info.txt` beside them. `bin/reproduce_remeasure.sh` takes the four bundles of the machine's architecture and accepts a bundle only when its SHA-256 equals this table, each of its three binaries reports the engine pin in `--help` (`bin/verify_binary.sh`) and `xretractor --build-info` equals the profile row byte for byte. Any other bundle stops the run before anything is measured, with the reason named: a SHA-256 that differs, a revision that differs, or the switches that differ.

What the table establishes and what it does not:

* The SHA-256 proves that the reviewer ran the bundle declared here. It does not prove that the bundle was built from the declared sources: the build happened on the author's machine. The proof of provenance stays a build from the pinned sources (§2.1, `REPRODUCE.md` §4), with which `bin/build_bundle.sh` can repeat the bundles.
* A rebuild does not give the same archive. The binaries embed their build time (`--help`), and the image follows the floating `debian:trixie-slim` tag and unpinned packages, so a later image may carry another compiler. What a rebuild must give is the same remeasured quantities. The bundles of this table give them: on x86_64 and on aarch64 their run equals the stored results, which come from the pi400 (aarch64) and the x86_64 host, built there with other compilers (§2.2).
