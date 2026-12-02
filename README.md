# rdb-artifact — the RetractorDB artifact package

This repository is the **entry point to the results**. It contains neither the
engine nor the research data — it contains the pins to them, a map of the
campaigns and the reproduction guide.

**Following a reference from the paper?** Open [Examples and supporting evidence, by paper section](roadmap/examples.md#examples-and-supporting-evidence) for the ECG program, the seven sharing checks, the calibration readings, the Flink pilot and the reproduction instructions.

For an overview of the package:

1. [`MAP.md`](MAP.md) — **what these results are**: which campaign answers which
   question, which verdict holds and which has been superseded. Without it the
   forty `results_*` directories in the experiment repository are unreadable.
2. [`MANIFEST.md`](MANIFEST.md) — **what they were measured on**: the full SHAs
   of the repositories and measurement revisions, one per campaign, plus archive
   checksums.
3. [`REPRODUCE.md`](REPRODUCE.md) — **how to repeat them**: analytic mode
   (regenerating the tables and figures from stored data) and measurement mode.
4. [`REVIEW_MIRROR.md`](REVIEW_MIRROR.md) — **how to prepare the
   double-anonymous version**: four sources with full revisions, a shared
   redaction configuration and an acceptance trial without credentials.
5. [`MIRROR_TRIAL.md`](MIRROR_TRIAL.md) — **the record of the acceptance
   trial**: what passed, what was skipped and where it was verified instead.
6. [`LITERATURE_PROTOCOL.md`](LITERATURE_PROTOCOL.md) — **the literature review
   behind the paper's positioning**: questions, criteria, search routes with
   dates and counts, the nearest-work matrices and the limits of the review.
7. [`roadmap/readme.md`](roadmap/readme.md) — **a guide to the paper itself**:
   where each claim is, what evidence backs it, what is context, the machine
   status of the proofs, worked RQL examples and a vocabulary. The ECG
   pipeline of Section 3 is in
   [`roadmap/examples.md`](roadmap/examples.md#example-ecg).

## What RetractorDB is

A continuous-query engine over streams with a declared rate, with the RQL
language and a plan compiler. Engine repository: `retractordb`. Experiment
repository: `rdb-experiment`. Both are pinned in [`MANIFEST.md`](MANIFEST.md).

## The pinning principle

**The package has no single historical engine SHA.** The default reproduction
and new measurements use a pinned snapshot of the current HEAD with tooling
fixes. The manifest separately preserves the actual revisions on which the
campaigns were run. Historical mode serves provenance auditing and never
presents a past measurement as a result obtained on HEAD.

## From zero, in three commands

```bash
git clone https://github.com/michalwidera/rdb-artifact.git
cd rdb-artifact
./bin/checkout.sh                 # clones and pins the repositories by SHA
./bin/reproduce_analytic.sh       # regenerates the paper's tables and numbers
```

You need no account, no credentials and nothing beyond this address.

## From the reviewer mirror, without git

If all you have is the anonymized mirror `retractordb-artifact`, you need neither git nor a clone. Download the mirror's ZIP archive (the address is printed in the paper; the service is `anonymous.4open.science`, the archive route `/api/repo/retractordb-artifact/zip`), extract it, change into the extracted directory and run:

```bash
bash bin/review.sh
```

Call it through `bash`: the mirror's archive stores every file with mode 0644, so `./bin/review.sh` is not executable there. The script fetches the inputs of the analytic path from the experiment mirror file by file, verifies each against `INPUTS.tsv`, regenerates the products, compares them with the stored ones and writes `review-report.md`. Exit status 0 is PASS, 1 is FAIL (the report names what failed), 2 is a missing prerequisite. Requirements, options and limits are in [`REPRODUCE.md`](REPRODUCE.md) §3, *Without git: from the reviewer mirror*.

To measure the deterministic quantities of the paper again on your own machine, rather than regenerate the tables from stored measurements, run `bash bin/review.sh --remeasure`. It takes prebuilt engine binaries for x86_64 or aarch64 from the mirror `retractordb-binaries`, checks them against the SHA-256 sums of [`MANIFEST.md`](MANIFEST.md) §7, runs the deterministic set (about 70 minutes, no git and no compiler) and compares every number with the stored result exactly. Timing is not part of it. Details in [`REPRODUCE.md`](REPRODUCE.md) §3, *Without a compiler: remeasuring the deterministic quantities*.

## State

The repository was created as step **K9b** of the research plan
(`paper-arXiv/<paper>/done/plan-realizacji-K9b.md`, where `<paper>` is the paper's directory in the private paper repository). State as of 2026-08-28:

* the manifest, the campaign map, pin verification and binary verification —
  **done**;
* analytic mode (`bin/reproduce_analytic.sh`) — **done**: eight groups out of
  eight regenerate from the stored data and agree with the stored products;
* measurement mode (`bin/reproduce_measure.sh`) — the platform and provenance
  preflight is **done**, including its refusal to start on a divergence;
* autonomy of the measurement run (W-1) — **verified empirically** on the
  measurement machine with the control host cut off; evidence in
  [`tables/w1/`](tables/w1/);
* raw archives — **18 of 18 in the experiment repository**, one of them in parts;
* five frozen reviewer mirrors — **done**: four created on 2026-08-26 and the bundles mirror `retractordb-binaries` on 2026-11-09, which took the place of the Polish documentation mirror (the free plan of the service allows five); checked without credentials and valid until 2027-08-25; the full verdict, the omissions and the checksums are recorded in [`MIRROR_TRIAL.md`](MIRROR_TRIAL.md);
* the analytic path from the reviewer mirror without git (`bin/review.sh`) — **done**, run against the live experiment mirror and, on 2026-11-08, from the ZIP of the re-pointed `retractordb-artifact` mirror alone (*Seventh trial* of [`MIRROR_TRIAL.md`](MIRROR_TRIAL.md));
* remeasurement of the deterministic quantities from prebuilt engine bundles (`bin/review.sh --remeasure`, bundles in `rdb-binaries`) — **done** on x86_64 and aarch64 against a simulated mirror of the pins on 2026-11-08, and on 2026-11-09 on both platforms from the mirrors alone (*Eighth trial* of [`MIRROR_TRIAL.md`](MIRROR_TRIAL.md));
* open: the DOI (decision D-2), after the paper is accepted and before its camera-ready version; during double-blind review the anonymous mirrors serve instead, since a public archival record names the author.

The paper repository `paper-arXiv` is pinned but **private until review** and is
**not needed for reproduction** (decision D-6) — see
[`MANIFEST.md`](MANIFEST.md) §1.

The package's limits are listed in [`MANIFEST.md`](MANIFEST.md) §5 — read them
before treating an absence as a fault.

## License and citation

See [`CITATION.cff`](CITATION.cff). A DOI will be assigned after the paper is
accepted, before its camera-ready version (decision D-2 of the K9b plan).
