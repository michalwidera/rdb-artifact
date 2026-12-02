# Examples for the roadmap

RQL examples for the theorems listed in the [roadmap of the paper](readme.md). The plan fragments come from the compile mode `xretractor -c`. The record values were checked on the synthetic data described below. Terms are explained in the [vocabulary](vocabulary.md).

The examples need no compiler. They use the prebuilt engine bundles of the engine pin `a11f1a1d` ([`MANIFEST.md`](../MANIFEST.md) §1), served by the mirror `retractordb-binaries` and listed with their SHA-256 sums in [`MANIFEST.md`](../MANIFEST.md) §7. Three of the four profiles are used: `DEFAULT` (both passes on), `NO_R1_FACTOR` (only `RDB_OPT_FACTOR_MATCHED_HASH_TIMEMOVES` off) and `NO_R2_CANON` (only `RDB_OPT_COMMUTATIVE_ADD` off). Take the bundle of your architecture, for example `rdb-a11f1a1ddeb3-h9-DEFAULT-linux-x86_64.tar.gz`, check its SHA-256 against §7 (`sha256sum`), unpack it, and use its `bin/xretractor`. `xretractor --help` prints the revision, and `xretractor --build-info` the switch settings, which equal the bundle's `build-info.txt`. The bundles also enable the probe `RDB_BENCH_PROBE`, which does not change values. All plans and values of this file were generated on 2026-11-28 with the x86_64 bundles of the earlier pin `7e5659f4` and re-checked on 2026-11-29 with those of `a11f1a1d`: the same plans, output values and exit codes for every listing and all three profiles. The last section, the [ECG pipeline of Section 3](#example-ecg), is the exception: it illustrates the language rather than a theorem, and its values are those pinned in `bin/reproduce_remeasure.sh`.

In the commands below use the path to the `xretractor` of the chosen bundle. Run each execution in a separate working directory with a copy of the listing and the input data.

<a id="example-r1"></a>
## R1 example: interleave with matched shifts

Concerns Theorem 4.3: at the interleave node the R1 transformation `φ(τ_i(A), τ_k(B)) → τ_{i+k}(φ(A,B))` with `i·Δa = k·Δb` preserves the interval, the logical origin and every indexed record, and the tail does not grow.

As in Figure 1, `Δa = 1/10` and `Δb = 1/5`. For `i = 2` and `k = 1` the shifts span the same time, because `2·1/10 = 1·1/5`. The interleave exposes its record in a common schema, so the field is read through the name of the query's own stream: `lhs[0]` is the first field of the record from that query's `FROM`.

```rql
DECLARE v INTEGER STREAM A, 1/10 TEXTFILE 'a.txt'
DECLARE v INTEGER STREAM B, 1/5  TEXTFILE 'b.txt'
SELECT lhs[0] STREAM lhs FROM (A>2)#(B>1)
SELECT rhs[0] STREAM rhs FROM (A#B)>3
```

(The stream names `lhs` and `rhs` stand for the left-hand and the right-hand side of the transformation.)

Compilation (`xretractor r1.rql -c`, `DEFAULT` bundle) shows that R1 brought the left form to the right one: both monitors read one shared interleave substrate and shift it by `i + k = 3` slots. The source streams and the field programs are omitted from this and the following plan fragments.

```
STREAM_HASH_A_B(1/15)   tail=2
    :- PUSH_STREAM(A)
    :- PUSH_STREAM(B)
    :- STREAM_HASH
lhs(1/15)   origin=3
    :- PUSH_STREAM(STREAM_HASH_A_B)
    :- STREAM_TIMEMOVE(3)
rhs(1/15)   origin=3
    :- PUSH_STREAM(STREAM_HASH_A_B)
    :- STREAM_TIMEMOVE(3)
```

By equation (1) the interval of the result is `(1/10·1/5)/(1/10+1/5) = 1/15`, and the origin of both monitors is 3. The shift by three slots shortens the tail of the shared interleave from 2 to `max(0, 2-3) = 0`. The comparison of both plans is in the [R1 tail example](#example-tail).

Save the listing as `r1.rql` in a separate working directory. Generate the data, run the engine without waiting for the wall clock, and read the stored `INTEGER` values.

```bash
seq 1 80 > a.txt
seq 100 100 8000 > b.txt
xretractor r1.rql -r -k -f -m 48
od -An -v -td4 lhs
od -An -v -td4 rhs
```

With R1 on (`DEFAULT`), both outputs hold 32 records each and start with `100, 1, 2, 200, 3, 4`. With only R1 off (`NO_R1_FACTOR`), `lhs` has 30 records and `rhs` 32. The first 30 records are identical.

At the engine pin `a11f1a1d`, declaring even one `VAR` variable disables R1 in the whole plan. Shortening the tail could change the slot in which a query reads the value of the variable or executes a `SET` rule, including one attached later ad hoc. Adding the line `VAR g = 0` to the listing above makes the `DEFAULT` bundle compile `lhs` as the `NO_R1_FACTOR` bundle does, with a separate shift substrate for each input, and `lhs` again has 30 records.

<a id="counterexample-r1"></a>
### Counterexample with unmatched shifts

Figure 1 and the end of Section 4: with `i = k = 1` the condition `1·1/10 = 1·1/5` does not hold, although the operators are the same.

```rql
DECLARE v INTEGER STREAM A, 1/10 TEXTFILE 'a.txt'
DECLARE v INTEGER STREAM B, 1/5  TEXTFILE 'b.txt'
SELECT unmatched[0] STREAM unmatched FROM (A>1)#(B>1)
SELECT rhs[0]       STREAM rhs       FROM (A#B)>2
```

The compiler leaves `unmatched` untransformed, with a separate shift substrate for each input, also in the `DEFAULT` bundle:

```
STREAM_TIMEMOVE_1_A(1/10)   origin=1
    :- PUSH_STREAM(A)
    :- STREAM_TIMEMOVE(1)
STREAM_TIMEMOVE_1_B(1/5)    origin=1
    :- PUSH_STREAM(B)
    :- STREAM_TIMEMOVE(1)
unmatched(1/15) tail=2  origin=2
    :- PUSH_STREAM(STREAM_TIMEMOVE_1_A)
    :- PUSH_STREAM(STREAM_TIMEMOVE_1_B)
    :- STREAM_HASH
STREAM_HASH_A_B(1/15)   tail=2
    :- PUSH_STREAM(A)
    :- PUSH_STREAM(B)
    :- STREAM_HASH
rhs(1/15)   origin=2
    :- PUSH_STREAM(STREAM_HASH_A_B)
    :- STREAM_TIMEMOVE(2)
```

Both forms have interval `1/15` and origin 2. For the same input files as in the R1 example the first records are as follows.

| Logical index `n` | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| `unmatched` | 1 | 100 | 2 | 3 | 200 | 4 |
| `rhs` | 100 | 1 | 2 | 200 | 3 | 4 |

In two slots of every period of three slots the plans select different source records. With this data this shows as a difference in values.

<a id="example-tail"></a>
## R1 tail example: the right side has no longer tail, and the inequality can be strict

Concerns the latency part of Theorem 4.3, the inequality `W(τ_{i+k}(φ(A,B))) ≤ W(φ(τ_i(A), τ_k(B)))`. In the model of Definition 4.1 record `n` is emitted at time `(n+1+W)Δ`. A shorter tail means an earlier emission slot for the same values.

To see both forms, compile the same listing with the bundles `NO_R1_FACTOR` and `DEFAULT`. The two profiles differ only in the R1 setting.

```rql
DECLARE v INTEGER STREAM A, 1/10 TEXTFILE 'a.txt'
DECLARE v INTEGER STREAM B, 1/5  TEXTFILE 'b.txt'
SELECT lhs[0] STREAM lhs FROM (A>2)#(B>1)
```

Without R1 (`NO_R1_FACTOR`; the left side, an interleave of shifted inputs):

```
STREAM_TIMEMOVE_2_A(1/10)   origin=2
    :- PUSH_STREAM(A)
    :- STREAM_TIMEMOVE(2)
STREAM_TIMEMOVE_1_B(1/5)    origin=1
    :- PUSH_STREAM(B)
    :- STREAM_TIMEMOVE(1)
lhs(1/15)   tail=2  origin=3
    :- PUSH_STREAM(STREAM_TIMEMOVE_2_A)
    :- PUSH_STREAM(STREAM_TIMEMOVE_1_B)
    :- STREAM_HASH
```

With R1 (`DEFAULT`; the right side, a shifted interleave):

```
STREAM_HASH_A_B(1/15)   tail=2
    :- PUSH_STREAM(A)
    :- PUSH_STREAM(B)
    :- STREAM_HASH
lhs(1/15)   origin=3
    :- PUSH_STREAM(STREAM_HASH_A_B)
    :- STREAM_TIMEMOVE(3)
```

Both plans have interval `1/15` and origin 3. The tail of the public output `lhs` falls from 2 to 0. At `Δ = 1/15 s` this moves the model emission slot `2/15 s` (about 133 ms) earlier for the same record values.

Where these numbers come from (Section 5, equation 10): `Δa/Δb = 1/2`, so `p = 1`, `q = 2`, `L = p + q = 3`. The input tails are zero, also after the shift (`max(0, 0 - m) = 0`), so the interleave tail on both sides is `max(⌈0·3/2⌉, ⌈(1·3 - 1)/1⌉) = 2`. The left side leaves this tail on the output. The right side shortens it by the shift by `L = 3` (Table 1, shift row): `max(0, 2 - 3) = 0`. This is the strict instance from the proof of the theorem.

With the rates reversed (`A` every `1/5`, `B` every `1/10`) the condition requires `i = 1`, `k = 2`, that is `(A>1)#(B>2)`. Then `p = 2`, `q = 1`, the interleave tail is `⌈(3 - 1)/2⌉ = 1`, and compilation gives `tail=1` without R1 and tail 0 with R1, again at origin 3. The interleave tail thus depends on the phase of the interval ratio, not only on its value.

The inequality is not always strict: when the input tails are so large that the interleave tail exceeds `L`, both sides can keep a positive tail. The theorem only guarantees that the right side never has a longer tail. Such a case was not compiled here.

<a id="example-r2"></a>
## R2 example: sharing the computation over `A+B` and `B+A`

R2 compares fingerprints of explicit `SELECT` computations whose `FROM` tree contains a stream sum `+`; other queries get no fingerprint. The fingerprint covers the interval, the `FROM` tree, the resolved field programs and their shapes. Origin and tail follow from the plan. When building the fingerprint the compiler orders the two children of every single `+` node, keeping the grouping of the tree. Therefore in this example `A+B` and `B+A` give the same `FROM` part of the fingerprint, and both expressions reach the same source fields. The F9-R2 family of Section 8 uses this arrangement.

The comparison uses the bundles `DEFAULT` and `NO_R2_CANON`. The second profile disables only the commutative canonicalization `RDB_OPT_COMMUTATIVE_ADD`. Ordinary structural deduplication stays on in both.

```rql
DECLARE x INTEGER STREAM A, 1/100 TEXTFILE 'a.txt'
DECLARE y INTEGER STREAM B, 1/100 TEXTFILE 'b.txt'
SELECT Sqrt(A[0]*A[0]+B[0]*B[0]) STREAM m1 FROM A+B
SELECT Sqrt(A[0]*A[0]+B[0]*B[0]) STREAM m2 FROM B+A
```

Without canonicalization of the operands the `FROM` fingerprints differ and each monitor computes the square root separately. The dump also shows the local field indices determined after the fingerprints are compared. The sum `B+A` arranges the fields so that in `m2` the field from `A` has index 1 and the field from `B` index 0.

```
m1(1/100)
    :- PUSH_STREAM(A)
    :- PUSH_STREAM(B)
    :- STREAM_ADD
    m1_0: INTEGER
        PUSH_ID(m1[0]) PUSH_ID(m1[0]) MULTIPLY
        PUSH_ID(m1[1]) PUSH_ID(m1[1]) MULTIPLY
        ADD CALL(Sqrt)
m2(1/100)
    :- PUSH_STREAM(B)
    :- PUSH_STREAM(A)
    :- STREAM_ADD
    m2_0: INTEGER
        PUSH_ID(m2[1]) PUSH_ID(m2[1]) MULTIPLY
        PUSH_ID(m2[0]) PUSH_ID(m2[0]) MULTIPLY
        ADD CALL(Sqrt)
```

With R2 both computations have the same fingerprint. The compiler picks the plan of `m1` as the representative of the group, copies its computation into `STREAM_SELECT_m1` and redirects both public monitors to this substrate.

```
STREAM_SELECT_m1(1/100)
    :- PUSH_STREAM(A)
    :- PUSH_STREAM(B)
    :- STREAM_ADD
    m1_0: INTEGER
        PUSH_ID(STREAM_SELECT_m1[0]) PUSH_ID(STREAM_SELECT_m1[0]) MULTIPLY
        PUSH_ID(STREAM_SELECT_m1[1]) PUSH_ID(STREAM_SELECT_m1[1]) MULTIPLY
        ADD CALL(Sqrt)
m1(1/100)
    :- PUSH_STREAM(STREAM_SELECT_m1)
    m1_0: INTEGER
        PUSH_ID(m1[0])
m2(1/100)
    :- PUSH_STREAM(STREAM_SELECT_m1)
    m2_0: INTEGER
        PUSH_ID(m2[0])
```

(The compiler prints each instruction on its own line; here they are joined three per line for brevity.)

In the plan with sharing the engine computes the square root once per record of the shared substrate. The monitors `m1` and `m2` keep their own names and public schemas. To check, save the listing as `r2.rql` in a separate directory and produce consecutive multiples of 3 and 4.

```bash
seq 3 3 240 > a.txt
seq 4 4 320 > b.txt
xretractor r2.rql -r -k -f -m 48
od -An -v -td4 m1
od -An -v -td4 m2
```

In both bundles both outputs hold 47 records each with the values `5, 10, 15, …, 235`. In the F9-R2 campaign, with `Q = 8` monitors in two forms, this mechanism gives a 50.0% reduction in logical materialization-write bytes per public record against the ablation (Table 3, Section 8) and a twofold fall of the work counter (campaign record, [Moved out of the 10 pt paper](readme.md#moved-out-of-the-paper)).

### Counterexample with a shift and a different logical origin

```rql
DECLARE x INTEGER STREAM A, 1/100 TEXTFILE 'a.txt'
DECLARE y INTEGER STREAM B, 1/100 TEXTFILE 'b.txt'
SELECT Sqrt(A[0]*A[0]+B[0]*B[0]) STREAM m1 FROM A+B
SELECT Sqrt(A[0]*A[0]+B[0]*B[0]) STREAM m2 FROM (B+A)>1
```

Both monitors use the same expression in `SELECT` and have interval `1/100`. The `FROM` tree of monitor `m2` contains an additional shift by one slot.

```
m1(1/100)
    :- PUSH_STREAM(A)
    :- PUSH_STREAM(B)
    :- STREAM_ADD
STREAM_ADD_B_A(1/100)
    :- PUSH_STREAM(B)
    :- PUSH_STREAM(A)
    :- STREAM_ADD
m2(1/100)  origin=1
    :- PUSH_STREAM(STREAM_ADD_B_A)
    :- STREAM_TIMEMOVE(1)
```

(The field programs are omitted; they are as in the plan without R2.)

The logical origin of `m2` is 1, while `m1` starts at 0. For `n ≥ 1` the record `m2[n]` corresponds to `m1[n-1]`. On the data of the previous example, at index 1 `m1` holds 10 and `m2` holds 5. The files can therefore share a prefix of values despite the difference after aligning the logical indices. With R2 on, both computations stay separate, because the shift changes the fingerprint of the `FROM` tree.

### Counterexample with field order in `SELECT *`

```rql
DECLARE x INTEGER STREAM A, 1/100 TEXTFILE 'a.txt'
DECLARE y INTEGER STREAM B, 1/100 TEXTFILE 'b.txt'
SELECT * STREAM m1 FROM A+B
SELECT * STREAM m2 FROM B+A
```

Interval, origin and tail are the same. The projection of the full record keeps the field order of `FROM`, so on the same data the first record of `m1` has the values `(3, 4)` and the first record of `m2` has `(4, 3)`. In the plan with R2 on, the computations stay separate and every output keeps its own ordered schema.

<a id="example-ecg"></a>
## ECG example (Section 3): the feature pipeline with rate reduction

Section 3 of the paper describes this program in prose and refers to the artifact for its text. It is the offload variant of the Pan-Tompkins-style feature pipeline on MIT-BIH record 205: the five stages of Section 3, followed by a de-interleave that sends the features upstream at one tenth of the input rate. It is an illustration on real data, not part of any campaign, and not a clinical detector.

**Where the file is.** `examples/ecg/rec205_h10/rec205-offload.rql` in the engine pin `a11f1a1d` ([`MANIFEST.md`](../MANIFEST.md) §1), served by the mirror `retractordb-engine` at the same path. Its SHA-256 is `cacc712add42b09f8320c88e4ce75b239799d25b48bfe66b2e07e254d4c60761`, the value [`REMEASURE.tsv`](../REMEASURE.tsv) pins for it. The directory also holds `measure.sh` (one run) and `experiment.sh` (the gate over several run lengths). The input data are in the neighbouring directory `examples/ecg/rec205` (`rec205`, `bp_coef.txt`, `d_coef.txt`), which the program reads through relative paths. The variant without rate reduction and the filter coefficients are described in the documentation pin (mirror `documentation-rdb`, `usage-examples/ecg-visualization-mit-bih.md`).

The program follows. The code lines are those of the file. The file's comments are in Polish, so they are replaced here with shorter English ones.

```rql
# Named results and compiler substrates stay in memory by default.
DEFAULT VOLATILE

DECLARE MLII INTEGER, V1 INTEGER STREAM ecg, 1/360 BINFILE '../rec205/rec205'
DECLARE bp_coef INTEGER[25] STREAM bpf, 1 TEXTFILE '../rec205/bp_coef.txt'
DECLARE d_coef INTEGER[5] STREAM df, 1 TEXTFILE '../rec205/d_coef.txt'

# Reference: what the link would carry raw (both channels, full rate)
SELECT ecg.MLII, ecg.V1 STREAM ecg_raw FROM ecg PERSISTENT

SELECT ecg.MLII STREAM mlii FROM ecg

# 1. Bandpass 5-15 Hz: 25-tap FIR convolution
SELECT mlii[_]*bpf[_] STREAM bp_acc FROM mlii@(1,25)+bpf
SELECT int(bp_acc[0]/1000) STREAM bp_out FROM SUMC(bp_acc)

# 2. Differentiation: 5-tap FIR, the same idiom
SELECT bp_out[_]*df[_] STREAM d_acc FROM bp_out@(1,5)+df
SELECT int(d_acc[0]) STREAM d_out FROM SUMC(d_acc)

# 3. Squaring (/1000 prevents int32 overflow)
SELECT d_out[0]^2/1000 STREAM sq_out FROM d_out

# 4. Moving-window integration over 30 samples (~83 ms), limits the band
SELECT int(sq_out[0]) STREAM mwi FROM AVG(sq_out@(1,30))

# 5. Adaptive threshold: moving average over 180 samples (0.5 s)
SELECT int(mwi[0]) STREAM mwi_thr FROM AVG(mwi@(1,180))

# Features: envelope and detection signal, full rate
SELECT mwi[0]*5, (mwi[0]-mwi_thr[0]*2)*5 STREAM qrs_feat FROM mwi+mwi_thr

# Stream sent upstream: 10x decimation
SELECT * STREAM qrs_ship FROM qrs_feat&1/324 PERSISTENT
```

How to read it:

* **Window in `FROM`.** In `@(h,w)`, `h` is the window step and `w` its signed size. The wildcard `[_]` takes its width from the schema of the `FROM` clause, that is the 25 slots the window over `mlii` brings there, so `mlii[_]*bpf[_]` forms the 25 products and `SUMC` adds them.
* **Integer arithmetic.** `SUMC` and `AVG` over an `INTEGER` field give a `RATIONAL`, so each stage returns to `INTEGER` with an explicit `int`. Without the casts the denominators grow from stage to stage and the rational type overflows.
* **De-interleave.** `&` selects a subsequence of records, without interpolation or filtering. Its argument is the interval of the stream that is **removed**: for 10x decimation of `1/360` it is `1/324`, because `(1/36 · 1/324) / (1/36 + 1/324) = 1/360` by equation (1). The selection is admissible only after stage 4 has limited the envelope band to about 12 Hz, below the 18 Hz Nyquist frequency of the sent stream.

**Running it.** The run is paced in real time: 180,000 source slots (500 s of signal) take about 8 minutes. Put the `bin` directory of the `DEFAULT` bundle first on `PATH` (see the beginning of this file) and keep the relative layout of `examples/ecg/rec205` and `examples/ecg/rec205_h10`:

```bash
cd examples/ecg/rec205_h10
./measure.sh 180000                              # one run, 500 s of signal
./experiment.sh 36000 72000 108000 180000        # the gate, as reproduce_remeasure.sh runs it
```

The scripts print their messages in Polish. `bin/reproduce_remeasure.sh` (group `ecg`, [`REPRODUCE.md`](../REPRODUCE.md) §3) runs the same gate on the bundles and compares the result with these pinned values:

| Source slots | Signal | `ecg_raw` records / bytes | `qrs_ship` records / bytes | Ratio | Tail deficit (records) |
|---|---|---|---|---|---|
| 36,000 | 100 s | 35,999 / 287,992 | 3,540 / 28,320 | 10.1692 | 59 |
| 72,000 | 200 s | 71,999 / 575,992 | 7,140 / 57,120 | 10.0839 | 59 |
| 108,000 | 300 s | 107,999 / 863,992 | 10,740 / 85,920 | 10.0558 | 59 |
| 180,000 | 500 s | 179,999 / 1,439,992 | 17,940 / 143,520 | 10.0334 | 59 |

In steady state the ratio is exactly 10 (90% less traffic). The excess over 10 is the startup tail of `qrs_ship`: a constant loss of 59 records (`O+W = 23+36`), the same at every run length. A loss that grew with the run would be a leak, not a tail.
