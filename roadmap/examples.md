# Examples for the roadmap

Use the RQL examples below to follow the [paper's argument](readme.md), or jump to the [supporting evidence by paper section](#examples-and-supporting-evidence). The plan fragments below come from `xretractor -c`. Definitions are in the [vocabulary](vocabulary.md).

## Running the RQL examples

The examples need no compiler. They use the prebuilt engine bundles of the engine pin `806a2cce` ([`MANIFEST.md`](../MANIFEST.md) §1), served by the mirror `retractordb-binaries` and listed with their SHA-256 sums in [`MANIFEST.md`](../MANIFEST.md) §7. Three of the four profiles are used: `DEFAULT` (both passes on), `NO_R1_FACTOR` (only `RDB_OPT_FACTOR_MATCHED_HASH_TIMEMOVES` off) and `NO_R2_CANON` (only `RDB_OPT_COMMUTATIVE_ADD` off). Take the bundle of your architecture, for example `rdb-806a2cce2447-h9-DEFAULT-linux-x86_64.tar.gz`, check its SHA-256 against §7 (`sha256sum`), unpack it, and use its `bin/xretractor`. `xretractor --help` prints the revision, and `xretractor --build-info` the switch settings, which equal the bundle's `build-info.txt`. The bundles also enable the probe `RDB_BENCH_PROBE`, which does not change values. All plans, output values and exit codes in the R1 and R2 examples below were verified with the x86_64 bundles of the engine pin `806a2cce`, in all three profiles. The [ECG example](#example-ecg) uses the values pinned in `bin/reproduce_remeasure.sh`.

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

At the engine pin `806a2cce`, declaring even one `VAR` variable disables R1 in the whole plan. Shortening the tail could change the slot in which a query reads the value of the variable or executes a `SET` rule, including one attached later ad hoc. Adding the line `VAR g = 0` to the listing above makes the `DEFAULT` bundle compile `lhs` as the `NO_R1_FACTOR` bundle does, with a separate shift substrate for each input, and `lhs` again has 30 records.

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

Swap the input intervals so that `A` arrives every `1/5 s` and `B` every `1/10 s`. The reduced ratio `Δa/Δb` changes from `1/2` to `2/1`. The smallest matched shifts are now `i = 1` and `k = 2`, giving `(A>1)#(B>2)`. Both input tails remain zero and the period still has three slots. With `p = 2` and `q = 1`, equation (10) gives an interleave tail of `⌈(3 - 1)/2⌉ = 1` instead of 2. Compilation gives `origin=3` for `lhs` in both profiles, with tail 1 under `NO_R1_FACTOR` and 0 under `DEFAULT`. The reduced ratio fixes the order of the records within the period.

The inequality is not always strict: when the input tails are so large that the interleave tail exceeds `L`, both sides can keep a positive tail. The theorem only guarantees that the right side never has a longer tail. Such a case was not compiled here.

<a id="example-r2"></a>
## R2 example: sharing the computation over `A+B` and `B+A`

R2 compares keys of explicit `SELECT` computations whose `FROM` tree contains a stream sum `+`; other queries get no key. The key covers the exact rational interval, the `FROM` tree, the resolved field programs and their shapes. Programs are compared token by token: opcode, operand type and full operand value, bitwise for floating-point constants (`shareEquivalentSelectComputations` in `src/retractor/lib/compiler.cpp` since engine `806a2cce`; up to `0a465708` the key was a textual fingerprint with six significant digits and no operand type, see [`MANIFEST.md`](../MANIFEST.md) section 2.1). Origin and tail follow from the plan. When building the key the compiler orders the two children of every single `+` node, keeping the grouping of the tree. Therefore in this example `A+B` and `B+A` give the same `FROM` part of the key, and both expressions reach the same source fields.

R2 conservatively builds no key, and so shares nothing, for a query with record windows (`MIN(e:N)` and the other windowed aggregates), for a field with an unresolved reference (`PUSH_ID1`-`PUSH_ID5`, `PUSH_IDX`, `PUSH_TSCAN`) and for a field that refers to its own stream. These exclusions narrow the set of candidates. Both queries below qualify for R2.

The comparison uses the bundles `DEFAULT` and `NO_R2_CANON`. The second profile disables only the commutative canonicalization `RDB_OPT_COMMUTATIVE_ADD`. Ordinary structural deduplication stays on in both.

```rql
DECLARE x INTEGER STREAM A, 1/100 TEXTFILE 'a.txt'
DECLARE y INTEGER STREAM B, 1/100 TEXTFILE 'b.txt'
SELECT Sqrt(A[0]*A[0]+B[0]*B[0]) STREAM m1 FROM A+B
SELECT Sqrt(A[0]*A[0]+B[0]*B[0]) STREAM m2 FROM B+A
```

Without canonicalization of the operands the `FROM` keys differ and each monitor computes the square root separately. The dump also shows the local field indices determined after the keys are compared. The sum `B+A` arranges the fields so that in `m2` the field from `A` has index 1 and the field from `B` index 0.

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

With R2 both computations have the same key. The compiler picks the plan of `m1` as the representative of the group, copies its computation into `STREAM_SELECT_m1` and redirects both public monitors to this substrate.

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

<a id="r2-write-counter"></a>
### Fewer computations can mean more writes

Run the two bundles in turn, each in a fresh directory and a separate Bash session so that `$` gives each run a distinct instance name. Save the listing as `r2.rql` and put the chosen bundle's `bin` directory first on `PATH`. The two probes report logical writes and executed work on standard error.

```bash
seq 3 3 240 > a.txt
seq 4 4 320 > b.txt
touch empty.toml
xretractor r2.rql -c
RDB_BENCH_LOGICAL=1 RDB_BENCH_WORK=1 xretractor r2.rql -r -k -f -m 48 \
  --config empty.toml -n "r2demo$$"
od -An -v -td4 m1
od -An -v -td4 m2
```

Both profiles keep the two public names and schemas. Each output contains the same 47 values, `5, 10, 15, …, 235`. In the `WORK` line, read `add: scalenia` for the number of stream-sum merges. In the `LOGICAL` line, divide `bajty` under `substrat` by `dopisania` under `publiczne` to get [logical bytes per public record](vocabulary.md#logical-byte).

| Profile | Stream-sum merges | Substrate bytes | Public appends | Bytes per public record |
|---|---:|---:|---:|---:|
| `NO_R2_CANON` | 94 | 0 | 94 | 0 |
| `DEFAULT` | 47 | 423 | 94 | 4.5 |

With one monitor per form (`A+B` and `B+A`), each monitor initially computes the norm directly in its public stream. R2 computes it once per input pair in the new shared substrate `STREAM_SELECT_m1`. This halves the merge count but adds 47 writes of 9 logical bytes each. A percentage reduction from zero bytes to a positive count is [undefined under the campaign rule][k26-verdict]. This offline run measures counts only and falls outside the preregistered campaign.

The [F9-R2 campaign counts][mechanism] illustrate why the distribution of monitors matters. At `Q = 2` both monitors use `A+B`, so both profiles already share the computation and write 26,991 bytes for 5,998 public appends. At `Q = 8` four monitors use each form. R2 combines two existing substrates into one, [halving both write volume per public record and the work count](#sharing-counts).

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

The logical origin of `m2` is 1, while `m1` starts at 0. For `n ≥ 1` the record `m2[n]` corresponds to `m1[n-1]`. On the data of the previous example, at index 1 `m1` holds 10 and `m2` holds 5. The files can therefore share a prefix of values despite the difference after aligning the logical indices. With R2 on, both computations stay separate, because the shift changes the key of the `FROM` tree.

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

Section 3 of the paper lists this program up to the feature stream `qrs_feat`, with shortened input paths and long lines broken by a backslash, and refers to the artifact for the rest. The file below is the offload variant of the Pan-Tompkins-style feature pipeline on MIT-BIH record 205: the five stages of Section 3, preceded by the reference stream `ecg_raw` and followed by a de-interleave that sends the features upstream at one tenth of the input rate. It is an illustration on real data, not part of any campaign, and not a clinical detector.

**Where the file is.** `examples/ecg/rec205_h10/rec205-offload.rql` in the engine pin `806a2cce` ([`MANIFEST.md`](../MANIFEST.md) §1), served by the mirror `retractordb-engine` at the same path. Its SHA-256 is `7cdd782118c41935d81a65947f31a9d62c7c8649b9c781ee6771858185c0bcc8`, the value [`REMEASURE.tsv`](../REMEASURE.tsv) pins for it. The directory also holds `measure.sh` (one run) and `experiment.sh` (the gate over several run lengths). The input data are in the neighbouring directory `examples/ecg/rec205` (`rec205`, `bp_coef.txt`, `d_coef.txt`), which the program reads through relative paths. The variant without rate reduction and the filter coefficients are described in the documentation pin (mirror `documentation-rdb`, `usage-examples/ecg-visualization-mit-bih.md`).

The listing preserves the RQL statements and summarizes the Polish comments in English.

```rql
# Named results and compiler substrates stay in memory by default.
DEFAULT VOLATILE

# Abbreviations: INT = INTEGER, BFILE = BINFILE, TFILE = TEXTFILE, as in the paper's listing.
DECLARE MLII INT, V1 INT STREAM ecg, 1/360 BFILE '../rec205/rec205'
# The coefficients are one record that wraps every period; LOOP keeps the wrap also under -u (--until-eof).
DECLARE bp_coef INT[25] STREAM bpf, 1 TFILE '../rec205/bp_coef.txt' LOOP
DECLARE d_coef INT[5] STREAM df, 1 TFILE '../rec205/d_coef.txt' LOOP

# Reference: what the link would carry raw (both channels, full rate)
SELECT ecg.MLII, ecg.V1 STREAM ecg_raw FROM ecg PERSISTENT

SELECT ecg.MLII STREAM mlii FROM ecg

# 1. 25-tap low-pass FIR filter
SELECT mlii[_]*bpf[_] STREAM bp_acc FROM mlii@(1,25)+bpf
SELECT int(bp_acc[0]/1000) STREAM bp_out FROM SUMC(bp_acc)

# 2. Differentiation: 5-tap FIR, the same idiom
SELECT bp_out[_]*df[_] STREAM d_acc FROM bp_out@(1,5)+df
SELECT int(d_acc[0]) STREAM d_out FROM SUMC(d_acc)

# 3. Square the result and divide by 1000
SELECT d_out[0]^2/1000 STREAM sq_out FROM d_out

# 4. Smooth the squared signal with a 30-sample moving average (~83 ms)
SELECT int(sq_out[0]) STREAM mwi FROM AVG(sq_out@(1,30))

# 5. Adaptive threshold: moving average over 180 samples (0.5 s)
SELECT int(mwi[0]) STREAM mwi_thr FROM AVG(mwi@(1,180))

# Features: envelope and detection signal, full rate
SELECT mwi[0]*5, (mwi[0]-mwi_thr[0]*2)*5 STREAM qrs_feat FROM mwi+mwi_thr

# Stream sent upstream: 10x decimation
SELECT * STREAM qrs_ship FROM qrs_feat&1/324 PERSISTENT
```

**Filter response.** The original comment gives the band edges of the ideal filter used in the design (5 and 15 Hz). The 25 coefficients in `bp_coef.txt` sum to 494. Before the integer cast, the first stage has its maximum gain at DC (`494/1000 = 0.494`). The five coefficients in `d_coef.txt` sum to zero, so the differentiator removes the DC component.

* **Window in `FROM`.** In `@(h,w)`, `h` is the window step and `w` its signed size. The wildcard `[_]` takes its width from the schema of the `FROM` clause, that is the 25 slots the window over `mlii` brings there, so `mlii[_]*bpf[_]` forms the 25 products and `SUMC` adds them.
* **Integer arithmetic.** `SUMC` and `AVG` over an `INTEGER` field give a `RATIONAL`, so each stage returns to `INTEGER` with an explicit `int`. Without the casts the denominators grow from stage to stage and the rational type overflows.
* **De-interleave.** `&` selects records without interpolation or filtering. Its argument is the interval of the **removed** stream. Removing 324 records per second from 360 leaves 36 per second, so `qrs_feat&1/324` has interval `1/36 s` (equation 1).
* **Aliasing (Section 10).** The 30-sample moving average smooths the signal. Its first frequency-response zero is at `360/30 = 12 Hz`, but some components above the 18 Hz Nyquist frequency of the output can pass through. For example, before the integer cast, the filter's gain at 30 Hz is `|sin(30π·30/360) / (30 sin(π·30/360))| ≈ 0.129`. At 36 samples per second that component would alias to 6 Hz. The traffic measurements below do not quantify aliasing in record 205.

**Running it.** The run is paced in real time: 180,000 source slots (500 s of signal) take about 8 minutes. Put the `bin` directory of the `DEFAULT` bundle first on `PATH` (see the beginning of this file) and keep the relative layout of `examples/ecg/rec205` and `examples/ecg/rec205_h10`:

```bash
cd examples/ecg/rec205_h10
./measure.sh 180000                              # one run, 500 s of signal
./experiment.sh 36000 72000 108000 180000        # the gate, as reproduce_remeasure.sh runs it
```

The scripts print their messages in Polish. `bin/reproduce_remeasure.sh` (group `ecg`, [`REPRODUCE.md`](../REPRODUCE.md) §3) runs the same gate on the bundles and compares the result with these pinned values:

| Source slots | Signal | `ecg_raw` records / bytes | `qrs_ship` records / bytes | Ratio | Startup deficit (records) |
|---|---|---|---|---|---|
| 36,000 | 100 s | 35,999 / 287,992 | 3,540 / 28,320 | 10.1692 | 59 |
| 72,000 | 200 s | 71,999 / 575,992 | 7,140 / 57,120 | 10.0839 | 59 |
| 108,000 | 300 s | 107,999 / 863,992 | 10,740 / 85,920 | 10.0558 | 59 |
| 180,000 | 500 s | 179,999 / 1,439,992 | 17,940 / 143,520 | 10.0334 | 59 |

The steady-state byte ratio is 10 (90% less traffic). The last column gives the **startup deficit** in output records. Run `xretractor rec205-offload.rql -c` in the same directory to see `qrs_ship(1/36)` with logical origin `O = 23` and startup tail `W = 36`. Together they account for `O + W = 59` records. The script calls this column `tail_deficit` and computes `floor(raw_rec / 10) - ship_rec`. For the 100 s run, `floor(35,999 / 10) - 3,540 = 59`. The deficit stays fixed across the four runs, so the measured ratio approaches 10 as the run length grows.

## Examples and supporting evidence

Find the reference under the section where it appears in the paper. The links open the worked example in this package or the individual file in the anonymous reviewer mirror. Note on language: several frozen campaign files (`PREDEKLARACJA.md`, `WERDYKT.md`, `ANEKS-*`) are preserved verbatim in Polish so their frozen checksums stay intact; for the sharing campaign, [`SUMMARY_EN.md`][summary] summarizes the preregistration, verdict and file layout in English.

### Sections 2 and 3. Programs and specification counts

| Paper reference | Example and source |
|---|---|
| 2.1, RQL and stored streams | To interpret an output, start with the documentation's two-field record example under “A default artifact”. It shows how the descriptor, payload, null/gap index and shadow files fit together. [Storage files][storage] · [RQL syntax][syntax] |
| 2.1, counts per family | In the unmodified F1 program, the counts of explicit loops, window state and pacing constructs (C1, C3, C4) are 0, 0, 0 in RQL, 2, 1, 4 in Python, and 3, 1, 4 in Flink. Each of the 15 comparisons checks 2,000 positions against the oracle. The separate edit-site comparison gives RQL 0, 1 and 2 wins out of four changes in F1, F2 and F3 respectively. [Construct counts][k22-counts] · [Oracle results][k22-oracle] · [Edit-site counts][k22-edits] |
| 3, ECG on MIT-BIH record 205 | The worked example includes the complete offload program, filter stages, run commands and output counts. Over 500 seconds the raw stream carries 10.03 times as many bytes as `qrs_ship`. The startup deficit is 59 records (`O+W = 23+36`). [Offload program and results](#example-ecg) · [Original ECG walkthrough][ecg-doc] |

### Sections 4 and 5. Proofs and oracle checks

**Theorem 4.3.** Compare the output records when the input shifts [span the same time](#example-r1) and when they [differ in duration](#counterexample-r1). For the two engine checks cited after the proof, `ProofOracle.plan_emission_schedule` compares the emission schedule with the model, and `ProofOracle.r1_plan_admissible` compares the records downstream of R1. The proof-mode instructions include the command to build and run the engine tests. [Theorem-to-test table](lean.md#machine-status-thm-4-3) · [Engine test cases][proof-tests] · [Proof mode, §6](../REPRODUCE.md#6-proof-mode--checking-the-lean-formalization)

**Table 1.** The final K24e oracle runs used seeds `20260818` and `20260820`, with 10,010 plans per seed. The first is the in-sample seed. The second was reserved for confirmation after the oracle's search limit interrupted an earlier run. The acceptance criteria require exact origin and tail for all nine operator kinds of that generated corpus. The record-window row of Table 1 (`MIN(e : N)` over the last `N` records in a `SELECT` list) lies outside that corpus and was checked separately in K24f ([`MAP.md`, K24f row](../MAP.md)). [Plan generator][k24-gen] · [Criteria][k24-protocol] · [Seed selection and amendment][k24-amend] · [In-sample verdict][k24-in] · [Confirmation verdict][k24-out] · [Node observations for 20260818][nodes18] · [Node observations for 20260820][nodes20]

<a id="interleave-phase-evidence"></a>

The phase in equation (9) is a position within the period. The reduced ratio `p/q` fixes which input supplies each position. With both input tails at zero, simply converting them to output slots gives zero. Equation (10) instead gives `⌈(p+q-1)/p⌉ ≥ 1` slots. K24b observed that shortfall in all 2,310 nodes examined and K24d confirmed it. The Lean results are `exactInterleaveTail_closed` and `exactInterleaveTail_declared_pos`. [Table 1 proofs](lean.md#machine-status-table-1) · [H10b node observations][phase-nodes] · [H10b in the campaign map](../MAP.md#hypotheses--state)

### Sections 6 and 7. Protocols, measurements and the plan-size result

| Paper reference | What to inspect |
|---|---|
| 6, preregistration and analysis | For the plan-size study, the K6c protocol specifies the 10% rule and the analysis script applies it to the runs. For sharing, K23 is the first registration of the primary thresholds. K26v3 records the protocol and decision script used for Table 3. [K6c protocol][k6-protocol] · [K6c analysis][k6-analysis] · [First sharing protocol][k23-protocol] · [K26v3 protocol][k26-protocol] · [K26v3 decision script][k26-verdict] |
| 6, split between engine revisions | W2, W3, W4, W5 and W7 ran on the earlier engine revision. W8 and W9 ran after the IPC scheduling repair. The audit covered only two cells. The `ALGSTRUCT/STRUCT` ratio shifted by −0.0077 for `W2_Q32` and −0.0126 for `W3_d3`, both within the prespecified ±0.02 margin. The audit cannot establish the direction or size of the effect in W8 or W9. [Revision history][k6-protocol] · [Audit of the first repair][bias1] · [Audit of the scheduling repair][bias2] |
| 6, core assignment, kernel and machine state | The K6c W2 study records the worker configuration before and after the study, periodic load and temperature readings, and one timing row per run. In K26v3 the worker record gives `isolcpus=3 nohz_full=3 rcu_nocbs=3` and governor `performance`. For one run's temperature before and after execution, open `F9-R2/raw/block-01/q-1/order-4_DEFAULT/summary.tsv` in the archive below (38.946 °C and 39.920 °C). [Core assignment and sampling requirements][requirements] · [W2 before][state-before] · [W2 after][state-after] · [W2 samples][w2-samples] · [W2 runs][w2-runs] · [K26v3 worker][worker] · [F9-R2 raw archive][p8-archive] |
| 6, artifact only (not in the paper): 360 Hz timing anchor | In R618 K18c the median slot compute time was 851.6 µs and the maximum used 44.1% of the slot. [Timing measurement][anchor360] |
| 7, Table 2 and the cost model cited in §10 | The closest cell was `W9_Q08`: its median time ratio of 0.913 missed the 0.90 cutoff. The separate cost model was fitted on W2, W3, W5 and W7. Its mean absolute relative error on W4 and W9 was 258.3%. [13 cells of Table 2][k6-summary] · [Individual W9 runs][w9-runs] · [Held-out predictions and errors][cost] |
| 7, artifact only: which pass causes the slowdowns | The per-profile medians attribute the `W3_d3` regression to R1, not R2: 589.58 µs with the structural passes only (`STRUCT`), 642.46 µs with R1 added (`STRUCT_R1`) and 650.58 µs with all passes (`ALGSTRUCT`). `W2_Q01`, `W2_Q08` and `W3_d1` follow the same pattern (125.24 -> 132.07 -> 133.21, 606.25 -> 635.22 -> 642.99 and 602.33 -> 630.16 -> 636.34 µs). In these cells R1 has no second form to share with; the pattern is consistent with the effect Section 8 reports at `Q = 1, 2`, where R1 moves substrate writes onto the denser interleave slots. The compile-time ratio 1.894 of `W4_Q32` is 9.74 ms -> 18.45 ms per compilation. [Per-profile attribution and compile times][k6-summary] |
| 7, artifact only: the 13 cells on one engine revision | R593 repeated all 13 cells on one later engine revision, see [the replication](#replication-r593) below. |

### Section 8. Sharing programs, checks and results

**The three programs at eight monitors.** F9-R2 compares `A+B` with `B+A`. F9-R1 compares `(A>2)#(B>1)` with `(A#B)>3`. In F9-X each pair of monitors evaluates the same norm. Compare `m1` with `m7` to see the matched shifts, then `m7` with `m3` to see the reversed sum. The listing uses the current RQL spelling for file inputs. [Frozen F9-R2 program][rql-r2] · [Frozen F9-R1 program][rql-r1] · [Frozen F9-X program][rql-x] · [Campaign program and input generator][k26-gen]

```rql
STORAGE 'temp'
SUBSTRAT 'memory'

DECLARE front INTEGER STREAM A, 1/100  TEXTFILE 'front_vib.txt'
DECLARE front INTEGER STREAM B, 1/50   TEXTFILE 'front_cur.txt'
DECLARE rear INTEGER STREAM C, 1/100  TEXTFILE 'rear_vib.txt'
DECLARE rear INTEGER STREAM D, 1/50   TEXTFILE 'rear_cur.txt'

SELECT Sqrt(front*front+rear*rear) STREAM m1 FROM ((A>2)#(B>1)) + ((C>2)#(D>1))
SELECT Sqrt(front*front+rear*rear) STREAM m2 FROM ((A>2)#(B>1)) + ((C>2)#(D>1))
SELECT Sqrt(front*front+rear*rear) STREAM m3 FROM ((C#D)>3) + ((A#B)>3)
SELECT Sqrt(front*front+rear*rear) STREAM m4 FROM ((C#D)>3) + ((A#B)>3)
SELECT Sqrt(front*front+rear*rear) STREAM m5 FROM ((C>2)#(D>1)) + ((A>2)#(B>1))
SELECT Sqrt(front*front+rear*rear) STREAM m6 FROM ((C>2)#(D>1)) + ((A>2)#(B>1))
SELECT Sqrt(front*front+rear*rear) STREAM m7 FROM ((A#B)>3) + ((C#D)>3)
SELECT Sqrt(front*front+rear*rear) STREAM m8 FROM ((A#B)>3) + ((C#D)>3)
```

To inspect the compiled plan, save the listing as `f9x.rql` in an empty directory, put the four input files beside it, create the `temp` directory and run `xretractor f9x.rql -c` with the DEFAULT bundle. The unscaled program above uses the declared sensor intervals. The measurement rate is selected separately as described below. [Engine bundles and usage](#running-the-rql-examples) · [front_vib.txt][front-vib] · [front_cur.txt][front-cur] · [rear_vib.txt][rear-vib] · [rear_cur.txt][rear-cur]

**How R1 and R2 compose on `F9_X_Q8` (without running the binary).** Across the four compiler profiles (`matrix/mechanism.tsv` and the frozen plan dumps), neither pass alone collapses the four textual forms into a single shared `Sqrt` computation:

| Profile (paper name) | Active passes | Interleave & shift substrates | `STREAM_SELECT` substrates | Total substrates | Output tails (`m1..m8`) | `Sqrt` evals (`Q=8`) | B / public record (`Q=8`) | Median compute per slot [µs] (`Q=8`) |
|---|---|---:|---:|---:|---|---:|---:|---:|
| `NO_R1_NO_R2` (minimal ablation) | none (structural only) | 10 (2 `#`, 2 `>3`; 4 input `>`, 2 shifted `#`) | 4 (one per form) | 14 | `tail=2` (`m1,2,5,6`), `0` (`m3,4,7,8`) | 17,980 | 13.50 | 1442 |
| `NO_R1_FACTOR` | R2 only | 10 (both shift styles stay separate) | 2 (sum orders merged per style) | 12 | `tail=2` (`m1,2,5,6`), `0` (`m3,4,7,8`) | 8,990 | 11.25 | 1286 |
| `NO_R2_CANON` | R1 only | 4 (2 shared `#` + 2 `>3`) | 2 (sum operand order `(A#B)>3 + (C#D)>3` vs. `(C#D)>3 + (A#B)>3`) | 6 | all `0` | 8,992 | 6.75 | 1122 |
| `DEFAULT` (`ALGSTRUCT`) | R1 + R2 | 4 (2 shared `#` + 2 `>3`) | 1 (feeds all 8 monitors) | 5 | all `0` | 4,496 | 5.63 | 1067 |

The last two columns are a post hoc description added on 2026-12-13 (retractordb #678, P1.1), not part of the pre-registered verdict. `B / public record` is `substrate_bytes / public_appends` of the RDB rows of `matrix/mechanism.tsv` at `Q=8` (natural Flink 36.00, manually shared Flink 5.625). The median compute per slot is the median over the 20 blocks of `compute_median_ns` in `matrix/timing.tsv` at `Q=8`, measured on the pi400 at the rate factor 4. A median of block medians is not the median of all slots.

Only when R1 first brings both shift forms to `(A#B)>3` and `(C#D)>3` (dropping six substrates and shortening `m1, m2, m5, m6` from `tail=2` to `tail=0`) can R2 canonicalize the sum order and merge all four forms into one `STREAM_SELECT` substrate (14 -> 5 substrates, 4x fewer `Sqrt` evaluations than ablation and 87.5% fewer than natural Flink's 36,000).

<a id="measurement-rate-calibration"></a>

**Measurement-rate calibration (“tested rates and readings” in Section 8).** The [K26v3 slot table](https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/calib/slots.tsv) lists the five factors applied to the input intervals (1/4, 1/2, 1, 2 and 4) and the resulting slot durations in milliseconds for each family. The [calibration result](https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/WERDYKT.md) gives the selected factor, 4. At `Q = 32`, the worst p99 compute time was 41.7% of the shortest slot for its family, within the 50% limit. For individual readings, open the [raw calibration archive](https://anonymous.4open.science/api/repo/retractordb-experiment/file/artifacts/K26v3/k26v3_calib.tar.gz). The `compute_ns` column gives the compute time for each slot in nanoseconds. For the run that determined the 41.7% figure, see `k26v3_calib/NO_R1_FACTOR/F9_X_s4_1/slot.csv`.

<a id="sharing-gates"></a>

**The seven checks before Table 3.** Each ran once per family. All 21 entries read `PASS` in the status column and `clean` in the classification column. [All 21 results][k26-gates] · [Gate implementations][k26-gate-code]

| Gate | What it checks |
|---|---|
| `corpus_validity` | The frozen programs match the generator, all 84 compilations succeed and the four invalid variants are rejected. |
| `oracle_mutants` | The oracle rejects deliberately incorrect outputs. |
| `oracle_values` | Public output values agree with the reference across at least 2,000 records per output. |
| `counter_known_answer` | Instrumented counters give the expected answers on 36 test cases. |
| `public_identity` | For profiles with the same R1 setting, the public artifacts match byte for byte. Across R1 settings, the descriptors and common prefix agree, both runs are free of nulls and gaps, and enabling R1 preserves at least as many records. |
| `near_miss_controls` | Similar-looking computations that select different records remain separate. |
| `no_materialization` | A program with no intermediate materialization reports zero substrate bytes. |

<a id="sharing-counts"></a>

**Counts behind Table 3 and Figure 3.** Read `substrate_bytes / public_appends` for the write volume per public record. For F9-R2 at `Q=8`, `DEFAULT` writes 26,991 bytes and `NO_R2_CANON` writes 53,982 for the same 23,992 public appends. This gives 1.125 and 2.25 bytes per record, a 50% reduction. The costly-evaluation counts in those rows are 2,999 and 5,998. The same table lists substrate and work counts at every tested `Q`. Against the minimal ablation at eight monitors, work falls by factors of 2, 5 and 4 for F9-R2, F9-R1 and F9-X. [Counts by family, profile and Q][mechanism] · [Per-block timings][timing] · [Ratios, confidence intervals and verdict][summary]

**Small monitor counts.** At `Q = 1, 2` the measured byte savings over minimal ablation round to 0.0% in each family. For F9-R1 at `Q = 1`, different startup tails give slightly different record counts, so the [measured reduction][mechanism] is `100 × (1 − (40473/4496)/(40455/4494)) ≈ 0.0000099%`. For F9-R2 at `Q = 1` both profiles write zero substrate bytes. The [decision script][k26-verdict] assigns zero savings in that case. The [two-monitor example](#r2-write-counter) shows what changes when only the reference writes zero bytes.

<a id="history-capacity"></a>

**Required history at `Q = 8` (post hoc).** In the [K26v3 plan logs][capacity-k26], read `suma` on the `PLAN capacity` line of `corpus_validation/plans/<profile>/F9_*_Q8.stderr`. It sums the required history capacities across streams in the plan, counting records regardless of width. The [R593 replication][capacity-r593] gives the same totals. The last column uses the [write counters][mechanism] for the original campaign.

| Family | Minimal ablation | History, ablation (records) | History, `DEFAULT` (records) | Reduction in logical bytes written per public record |
|---|---|---:|---:|---:|
| F9-R1 | `NO_R1_FACTOR` | 21 | 12 | 50.0% |
| F9-R2 | `NO_R2_CANON` | 8 | 8 | 50.0% |
| F9-X | `NO_R1_NO_R2` | 44 | 24 | 58.3% |

In F9-R2, the write volume per public record halves while the plan still requires eight records of history. Neither measure establishes how much RAM the process uses.

**Open circles in Figure 3.** For F9-X at `Q=8`, compare each single-pass profile with `NO_R1_NO_R2`. All four profiles retain structural sharing. Compute the percentage reduction as `100 * (1 - bytes_per_record / baseline_bytes_per_record)` using the unrounded [counts][mechanism]. For each profile, map block number to `compute_median_ns` in the [timing table][timing]. Pass the profile and baseline maps, in that order, to [`paired_bootstrap_ratio`][k26-verdict]. With the frozen seed and 10,000 resamples of the 20 pairs, `NO_R1_FACTOR` (R2 only) gives 16.7% and 0.892 [0.886, 0.894]. `NO_R2_CANON` (R1 only) gives 50.0% and 0.778 [0.774, 0.794]. Both comparisons are descriptive and have no decision threshold.

<a id="time-ratios-by-q"></a>

**Time ratios at every `Q` (artifact only).** The verdict decides at `Q = 8` alone; `Q = 1, 2, 4` are trend controls and `Q = 16, 32` measure scaling. The table applies the frozen estimator of `verdict.py` (`paired_bootstrap_ratio`: ratio of block medians, `DEFAULT` over the family's minimal ablation, 20 blocks, 10,000 replications, the frozen seed) to the per-block timings of every `Q`. At `Q = 8` it reproduces Table 3; the other columns are not part of the frozen verdict.

| Family | `Q=1` | `Q=2` | `Q=4` | `Q=8` | `Q=16` | `Q=32` |
|---|---|---|---|---|---|---|
| F9-R2 | 0.997 [0.990, 1.002] | 0.994 [0.985, 0.999] | 0.862 [0.858, 0.867] | 0.917 [0.915, 0.927] | 0.956 [0.945, 0.994] | 0.975 [0.959, 0.991] |
| F9-R1 | 1.630 [1.623, 1.637] | 1.299 [1.285, 1.301] | 0.990 [0.986, 0.993] | 0.980 [0.950, 0.993] | 0.980 [0.940, 0.990] | 0.985 [0.940, 0.991] |
| F9-X | 1.477 [1.473, 1.480] | 1.296 [1.292, 1.298] | 0.759 [0.744, 0.760] | 0.740 [0.721, 0.744] | 0.798 [0.793, 0.825] | 0.890 [0.856, 0.896] |

`Q = 8` is not the best point in every family: F9-R2 has its lowest ratio at `Q = 4`, and F9-X is lowest at `Q = 8` by 0.019. From `Q = 4` on every upper bound lies below 1. The shrinking gain at `Q = 16, 32` is consistent with the construction of the families: the number of textual forms stays fixed (two in F9-R2 and F9-R1, four in F9-X), so sharing removes a fixed number of substrates while every monitor keeps its own public stream. F9-R1 stays within about 2% of 1 from `Q = 4` on, the band of the identical-plan controls. [Per-block timings][timing] · [Estimator][k26-verdict]

<a id="flink-pilot"></a>

**Flink pilot and rebuild.** The first three `m1` values are 1062, 741 and 435 in both the natural and manually shared plans. Their slot numbers start at 0 and 3 respectively. The pilot checks values against an independent oracle and checks slot continuity within each output. A mutant that retains the last value of each of the four sources fails the value comparison. The freeze check rebuilds and runs both ports, then verifies the regenerated evidence against the manifest. [Natural output][natural] · [Manual output][manual] · [16 stream checks][pilot-checks] · [Mutant and oracle][pilot-code] · [Rebuild check][freeze] · [Frozen checksums][hashes]

<a id="retrospective-comparison"></a>

For the retrospective application of the 10% rule, Table 3 gives the time ratios and intervals at `Q=8`. Applying that earlier rule would classify F9-X as improved and F9-R2 and F9-R1 as neutral. The preregistered sharing decision instead uses the 1.05 upper bound on the time ratio. [Sharing decision and intervals][summary]

<a id="replication-r593"></a>

**Replication on a later engine revision (artifact only, not in the paper).** The control replication R593 repeated the decisive class of the sharing campaign and the whole plan-size study on one later engine revision (named in [`MAP.md`](../MAP.md)). Each part has its confirmation criteria written into its README before the measurement, with the rule that an unconfirmed result goes to the author with its numbers instead of being repaired or rerun. It does not replace the numbers of the paper, which stay results of their own revisions.

- *Sharing at `Q = 8`* (240 runs, the same block randomization and frozen rate, without Flink): 3/3 families confirmed, with reductions equal to the prediction (1/2, 1/2, 7/12) and prices 0.9212 [0.9176, 0.9245] (F9-R2), 0.9921 [0.9897, 0.9945] (F9-R1) and 0.7510 [0.7303, 0.7526] (F9-X), against 0.917, 0.980 and 0.740 in Table 3. The reduction against Flink and `oracle_values` were not repeated. [R593 sharing result][r593-h9]
- *Plan-size study* (all 13 cells, 780 runs, the K6c classification rule unchanged): the same classes A = 0, B = 12, C = 1, the regression again in `W3_d3` (1.113 [1.110, 1.115]; Table 2: 1.103), `W9_Q08` 0.906 [0.900, 0.910], and both identical-plan controls including 1 (`W5_Q32` 0.999, `W7_Q32` 0.998). The largest change is `W8_Q08`, 0.990 -> 1.078, still class B. Absolute times were about 34% lower than in K6c. [R593 plan-size result][r593-k6c]
- *Caveat reported with the result:* the frozen K6c analyzer flags the run `CAMPAIGN INVALID`, because in the seven cells with R1 the artifact checksums split by R1. A host check shows equal descriptors and equal values on the common prefix, with no nulls or gaps; the R1 outputs are two records longer because the current R1 also shortens the tail, which Definition 4.2 admits (`Val` equal, `Lat` not longer). The flag stays in the frozen summary. [Observation check][r593-obs]

### Sections 9 and 10. Literature and reproduction

**Literature search.** The protocol gives the databases, search strings, dates, counts and exclusions. Its nearest-work matrices show which papers establish each part of the comparison. [Search routes and review protocol](../LITERATURE_PROTOCOL.md) · [Manifest entry](../MANIFEST.md#6-literature-review-protocol)

**Applicability to shipped examples.** Of 80 files per profile, 75 compiled and five were rejected as expected. All five R1 rewrites occurred in regression tests. The 18 R2 key canonicalizations spanned 13 files, including shipped examples. Canonicalizing a key alone does not establish sharing. A separate comparison found byte-identical plan listings with the optimizer on and off for all 27 shipped examples. [Survey of 80 programs][survey] · [27-example census][census]

**Reproduction.** The manifest identifies the engine, experiment data, documentation and binary bundles. From the extracted reviewer package, `bash bin/review.sh` regenerates the analysis. `bash bin/review.sh --remeasure` repeats the deterministic engine measurements on x86-64 or aarch64. The guide specifies the inputs, expected counts and scope of each run. [Repository pins](../MANIFEST.md#1-repositories-and-the-pinned-default-layout) · [Analytic run](../REPRODUCE.md#without-git-from-the-reviewer-mirror) · [Remeasurement](../REPRODUCE.md#without-a-compiler-remeasuring-the-deterministic-quantities) · [Recorded mirror trials](../MIRROR_TRIAL.md)

**What the 15 local acceptance checks covered.** The count in Section 10 refers to the checks below. The package holds the evidence for checks 1-14; check 15, the completion entry in the project plan, is a planning record outside the package.

| Checks | Acceptance criteria | Evidence in this package |
|---|---|---|
| 1-3 | Build the pinned layout in an empty directory, start from one public URL without credentials, regenerate the analytic products. | [Checkout](../bin/checkout.sh) · [Analytic procedure](../REPRODUCE.md) |
| 4-5 | Check platform and provenance before starting a measurement, and show that the worker finishes a trial after the control host disconnects. | [Measurement preflight](../bin/reproduce_measure.sh) · [Worker-disconnection trial](../tables/w1/README.md) |
| 6-8 | Pin immutable revisions, distinguish the reproduction engine from historical measurement revisions, and give every campaign a question and status. | [Revision manifest](../MANIFEST.md) · [Campaign map](../MAP.md) |
| 9-11 | Use standalone checkouts without a submodule or hidden example dependency, reject mismatched revisions, and regenerate the ECG figure from its specified window. | [Checkout](../bin/checkout.sh) · [Verification script](../bin/verify_pins.sh) · [ECG window](../REPRODUCE.md#the-figqrs-window) |
| 12-15 | Record the DOI or its pending status, resolve the manuscripts' manifest references, inventory the raw archives with sizes and checksums, and record completion in the project plan and schedule. | [DOI status](../README.md#state) · [Manifest and archive inventory](../MANIFEST.md#4-raw-archives). The planning and scheduling entries are in the private paper repository. |

[k22-counts]: https://anonymous.4open.science/r/retractordb-experiment/results_20260801_K22v5/results/constructs.csv
[k22-oracle]: https://anonymous.4open.science/r/retractordb-experiment/results_20260801_K22v5/results/semantic.csv
[k22-edits]: https://anonymous.4open.science/r/retractordb-experiment/results_20260801_K22v5/results/wins.csv
[k24-gen]: https://anonymous.4open.science/r/retractordb-experiment/results_20260818_K24e/generator.py
[k24-protocol]: https://anonymous.4open.science/r/retractordb-experiment/results_20260818_K24e/PREDECLARATION.md
[k24-amend]: https://anonymous.4open.science/r/retractordb-experiment/results_20260818_K24e/PREDECLARATION-2.md
[k24-in]: https://anonymous.4open.science/r/retractordb-experiment/results_20260818_K24e/VERDICT.md
[k24-out]: https://anonymous.4open.science/r/retractordb-experiment/results_20260818_K24e/VERDICT_oos.md
[k6-protocol]: https://anonymous.4open.science/r/retractordb-experiment/results_20260730_K6c/README.md
[k6-analysis]: https://anonymous.4open.science/r/retractordb-experiment/results_20260730_K6c/analyze.py
[k23-protocol]: https://anonymous.4open.science/r/retractordb-experiment/results_20260808_K23/PREDEKLARACJA.md
[k26-protocol]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/PREDEKLARACJA.md
[k26-verdict]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/verdict.py
[bias1]: https://anonymous.4open.science/r/retractordb-experiment/results_20260731_hygiene/results/summary.md
[bias2]: https://anonymous.4open.science/r/retractordb-experiment/results_20260731_hygiene217/results/summary.md
[requirements]: https://anonymous.4open.science/r/retractordb-experiment/REQUIREMENTS.md
[state-before]: https://anonymous.4open.science/r/retractordb-experiment/results_20260730_K6c/ablation/study_01_W2/state_before.md
[state-after]: https://anonymous.4open.science/r/retractordb-experiment/results_20260730_K6c/ablation/study_01_W2/state_after.md
[w2-samples]: https://anonymous.4open.science/r/retractordb-experiment/results_20260730_K6c/ablation/study_01_W2/metrics.csv
[w2-runs]: https://anonymous.4open.science/r/retractordb-experiment/results_20260730_K6c/ablation/study_01_W2/runs.csv
[worker]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/ANEKS-3_worker_srodowisko.tsv
[anchor360]: https://anonymous.4open.science/r/retractordb-experiment/results_20261111_R618_K18c/README.md
[r593-h9]: https://anonymous.4open.science/r/retractordb-experiment/results_20261103_R593_H9/R593_H9.md
[r593-k6c]: https://anonymous.4open.science/r/retractordb-experiment/results_20261103_R593_K6c/README.md
[r593-obs]: https://anonymous.4open.science/r/retractordb-experiment/results_20261103_R593_K6c/results/check_obs_r1.md
[k6-summary]: https://anonymous.4open.science/r/retractordb-experiment/results_20260730_K6c/results/summary.md
[w9-runs]: https://anonymous.4open.science/r/retractordb-experiment/results_20260730_K6c/ablation/study_07_W9/runs.csv
[cost]: https://anonymous.4open.science/r/retractordb-experiment/results_20260730_K6c/results/cost_model.md
[rql-r2]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/rql/F9_R2_Q8.rql
[rql-r1]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/rql/F9_R1_Q8.rql
[rql-x]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/rql/F9_X_Q8.rql
[k26-gen]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/gen_corpus.py
[k26-gates]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/matrix/gates.tsv
[k26-gate-code]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/run_gates.py
[capacity-k26]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/corpus_validation/plans/DEFAULT/F9_R2_Q8.stderr
[capacity-r593]: https://anonymous.4open.science/r/retractordb-experiment/results_20261103_R593_H9/corpus_validation/plans/DEFAULT/F9_R2_Q8.stderr
[mechanism]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/matrix/mechanism.tsv
[timing]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/matrix/timing.tsv
[summary]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/SUMMARY_EN.md
[natural]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/pilot/flink_runtime/natural/f9x_m1.csv
[manual]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/pilot/flink_runtime/manual/f9x_m1.csv
[pilot-checks]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/pilot/flink_runtime/verification.tsv
[pilot-code]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/pilot/verify_flink_f9x.py
[freeze]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/freeze_check.sh
[hashes]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/manifest.sha256
[storage]: https://anonymous.4open.science/r/documentation-rdb/data-processing-system-architecture/data-storage-format/files.md
[syntax]: https://anonymous.4open.science/r/documentation-rdb/query-language-construction/README.md
[ecg-doc]: https://anonymous.4open.science/r/documentation-rdb/usage-examples/ecg-visualization-mit-bih.md
[p8-archive]: https://anonymous.4open.science/api/repo/retractordb-experiment/file/artifacts/K26v3/k26v3_archives/K26v3-P8-F9-R2.tar.gz
[front-vib]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/data/main/front_vib.txt
[front-cur]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/data/main/front_cur.txt
[rear-vib]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/data/main/rear_vib.txt
[rear-cur]: https://anonymous.4open.science/r/retractordb-experiment/results_20260814_K26v3/data/main/rear_cur.txt
[nodes18]: https://anonymous.4open.science/api/repo/retractordb-experiment/file/results_20260818_K24e/raw/campaign_seed20260818.csv.gz
[nodes20]: https://anonymous.4open.science/api/repo/retractordb-experiment/file/results_20260818_K24e/raw/campaign_seed20260820.csv.gz
[survey]: https://anonymous.4open.science/r/retractordb-experiment/results_20260728_K4/results/summary.md
[census]: https://anonymous.4open.science/r/retractordb-experiment/results_20261111_R618/examples/census.tsv
[phase-nodes]: https://anonymous.4open.science/r/retractordb-experiment/results_20260804_K24b/raw/member_b_seed20260805.csv
[proof-tests]: https://anonymous.4open.science/r/retractordb-engine/test/UnitTest/test_proofOracle.cpp
