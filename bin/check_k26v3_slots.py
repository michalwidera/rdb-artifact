#!/usr/bin/env python3
"""Count the single slot overruns in the raw probes of the K26v3 matrix (H9, P8).

    python3 -I bin/check_k26v3_slots.py EXP [--rows OUT.tsv]

EXP is a checkout of rdb-experiment at the pinned revision (MANIFEST.md
section 1). The script reads only frozen files and changes nothing:

  results_20260814_K26v3/K26v3-P8_raw.index.tsv   SHA-256, size, entries, cells
  artifacts/K26v3/k26v3_archives/K26v3-P8-F9-*.tar.gz   the 1440 raw probes
  results_20260814_K26v3/matrix/timing.tsv        per-run median and p99
  results_20260814_K26v3/calib/slots.tsv          slot durations per scale

Checks, each one fails the run (exit 1):
  - every archive matches its row of the index (SHA-256, bytes, entries, cells);
  - each archive holds 480 probes */raw/block-*/q-*/order-*/slot.csv, one per
    row of timing.tsv for its family;
  - the median (int(statistics.median)) and the p99 (index int(0.99 n) of the
    sorted vector, counted from zero) recomputed from each probe equal
    compute_median_ns and compute_p99_ns of timing.tsv: the rules of
    reduce_results.py;
  - the shortest slot of the scale 4_1 in calib/slots.tsv equals slot_ns of
    timing.tsv for every family, which confirms the rate factor 4 of WERDYKT.md
    without the out-of-git results/ANEKS-1_rate.tsv.

Then it counts the slots whose compute_ns is above the longest slot of the
family (scale 4_1: 26.666667 ms for F9-R1 and F9-X, 40 ms for F9-R2). Such a
slot certainly overran: a lower bound on the overruns, because a slot of a
family may be shorter than its longest one. The count above the shortest slot
is the upper bound. The probe does not record the length of each slot, so the
exact count is not determined. The stop criterion of the campaign (verdict.py,
STOP-8: a lost record, or p99 above 80% of the shortest slot) is a different
quantity and is reported beside it.

Why: WERDYKT.md of K26v3 stated that the matrix had no single overrun. The
internal review of 2026-12-12 found 184 (retractordb #678, P0.2). This is a
post hoc descriptive check; the frozen verdict of H9 does not depend on it.

--rows OUT.tsv writes the slots above the longest slot, one per line, with
the wake lag of the next slot of the same probe (empty for the last one).

Result on 2026-12-13, rdb-experiment 65fbcf1d (the archives are unchanged
since the campaign):
    COUNT over_longest_slot=184 runs=173
    COUNT over_longest_slot_q8=25 runs=24
    COUNT over_shortest_slot=264 runs=241
in 7198560 slots of 1440 runs, lost_records 0, worst p99 34.545% of the
shortest slot; the longest single compute time is 987103484 ns (F9-R1,
NO_R1_FACTOR, Q=32, block 20). The --rows file is byte-identical to the list
of the review. The full list of COUNT lines is in REPRODUCE.md section 3.

Exit status: 0 - all checks passed (overruns are reported, not failures),
1 - a check failed, 2 - usage or environment.
"""
import csv
import hashlib
import io
import re
import statistics
import sys
import tarfile
from collections import Counter
from fractions import Fraction
from pathlib import Path

CAMPAIGN = "results_20260814_K26v3"
ARCHIVES = "artifacts/K26v3/k26v3_archives"
SCALE = "4_1"
CELLS_PER_FAMILY = 480
PROBE = re.compile(r"^(F9-(?:R1|R2|X))/raw/block-(\d+)/q-(\d+)/order-\d+_(\w+)/slot\.csv$")
HEADER = ["iter", "compute_ns", "wake_lag_ns", "e2e_ns"]
ROW_COLUMNS = ["family", "q", "profile", "block", "iter", "compute_ns", "family_max_slot_ns",
               "wake_lag_ns", "e2e_ns", "next_wake_lag_ns", "archive_member"]


class CheckFailed(Exception):
    pass


def read_tsv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def sha256_of(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def slot_bounds(path):
    """Shortest and longest slot in ns per family (F9-R1 style) at SCALE."""
    bounds = {}
    for row in read_tsv(path):
        if row["scale"] == SCALE:
            family = row["family"].replace("_", "-")
            bounds[family] = (int(Fraction(row["min_slot_ms"]) * 10**6),
                              int(Fraction(row["max_slot_ms"]) * 10**6))
    return bounds


def percentile99(values):
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int(0.99 * len(ordered)))]


def main(argv):
    args = list(argv)
    rows_out = None
    if "--rows" in args:
        at = args.index("--rows")
        if at + 1 >= len(args):
            print("usage: check_k26v3_slots.py EXP [--rows OUT.tsv]", file=sys.stderr)
            return 2
        rows_out = Path(args[at + 1])
        del args[at:at + 2]
    if len(args) != 1:
        print("usage: check_k26v3_slots.py EXP [--rows OUT.tsv]", file=sys.stderr)
        return 2
    exp = Path(args[0])
    campaign = exp / CAMPAIGN
    if not (campaign / "K26v3-P8_raw.index.tsv").is_file():
        print(f"{exp}: not a checkout of rdb-experiment ({CAMPAIGN} missing)", file=sys.stderr)
        return 2

    index = read_tsv(campaign / "K26v3-P8_raw.index.tsv")
    timing = {(r["family"], r["profile"], int(r["q"]), int(r["block"])): r
              for r in read_tsv(campaign / "matrix" / "timing.tsv")}
    bounds = slot_bounds(campaign / "calib" / "slots.tsv")

    for family in sorted({key[0] for key in timing}):
        slots = {int(r["slot_ns"]) for key, r in timing.items() if key[0] == family}
        if family not in bounds or slots != {bounds[family][0]}:
            raise CheckFailed(f"{family}: slot_ns of timing.tsv {sorted(slots)} is not the shortest "
                              f"slot of scale {SCALE} in calib/slots.tsv ({bounds.get(family)})")

    seen = set()
    rows = 0
    matched = 0
    over_max, over_min = [], Counter()
    for entry in index:
        archive = exp / ARCHIVES / entry["archive"]
        if not archive.is_file():
            raise CheckFailed(f"{archive}: missing")
        if archive.stat().st_size != int(entry["bytes"]):
            raise CheckFailed(f"{archive.name}: {archive.stat().st_size} bytes, index {entry['bytes']}")
        if sha256_of(archive) != entry["sha256"]:
            raise CheckFailed(f"{archive.name}: SHA-256 differs from the index")
        entries = 0
        cells = 0
        with tarfile.open(archive, "r:gz") as tar:
            for member in tar:
                entries += 1
                match = PROBE.match(member.name)
                if not match or not member.isfile():
                    continue
                family, block, q, profile = match[1], int(match[2]), int(match[3]), match[4]
                key = (family, profile, q, block)
                if key not in timing or key in seen:
                    raise CheckFailed(f"{member.name}: no row, or a second probe, in timing.tsv")
                seen.add(key)
                cells += 1
                lo, hi = bounds[family]
                text = io.TextIOWrapper(tar.extractfile(member), encoding="utf-8", newline="")
                reader = csv.reader(text)
                if next(reader) != HEADER:
                    raise CheckFailed(f"{member.name}: unexpected header")
                probe = [(int(r[0]), int(r[1]), int(r[2]), int(r[3])) for r in reader]
                compute = [r[1] for r in probe]
                rows += len(compute)
                stored = timing[key]
                if (int(statistics.median(compute)) != int(stored["compute_median_ns"])
                        or percentile99(compute) != int(stored["compute_p99_ns"])):
                    raise CheckFailed(f"{member.name}: median or p99 differs from timing.tsv")
                matched += 1
                for i, (it, ns, lag, e2e) in enumerate(probe):
                    if ns > lo:
                        over_min[key] += 1
                    if ns > hi:
                        nxt = probe[i + 1][2] if i + 1 < len(probe) else ""
                        over_max.append({"family": family, "q": q, "profile": profile,
                                         "block": block, "iter": it, "compute_ns": ns,
                                         "family_max_slot_ns": hi, "wake_lag_ns": lag,
                                         "e2e_ns": e2e, "next_wake_lag_ns": nxt,
                                         "archive_member": member.name})
        if entries != int(entry["entries"]) or cells != int(entry["cells"]):
            raise CheckFailed(f"{archive.name}: {entries} entries and {cells} cells, index "
                              f"{entry['entries']} and {entry['cells']}")
        if cells != CELLS_PER_FAMILY:
            raise CheckFailed(f"{archive.name}: {cells} probes, expected {CELLS_PER_FAMILY}")
    if seen != set(timing):
        raise CheckFailed(f"{len(set(timing) - seen)} rows of timing.tsv have no probe")

    runs_max = {(r["family"], r["profile"], r["q"], r["block"]) for r in over_max}
    q8 = [r for r in over_max if r["q"] == 8]
    worst = max(over_max, key=lambda r: r["compute_ns"]) if over_max else None
    p99_share = max((Fraction(int(r["compute_p99_ns"]), int(r["slot_ns"])), key)
                    for key, r in timing.items())
    lost = sum(int(r["lost_records"]) for r in timing.values())

    print(f"COUNT archives_verified={len(index)}")
    print(f"COUNT runs={len(seen)} timing_rows_matched={matched}/{len(timing)}")
    print(f"COUNT slot_rows={rows}")
    print(f"COUNT lost_records_total={lost}")
    share, (fam, prof, q, block) = p99_share
    print(f"COUNT worst_p99_share={float(share) * 100:.3f}% at {fam} {prof} Q={q} block={block}")
    print(f"COUNT over_longest_slot={len(over_max)} runs={len(runs_max)}")
    print(f"COUNT over_longest_slot_q8={len(q8)} "
          f"runs={len({(r['family'], r['profile'], r['block']) for r in q8})}")
    for name, field in (("family", "family"), ("profile", "profile"), ("q", "q")):
        counts = Counter(r[field] for r in over_max)
        print(f"COUNT over_longest_slot_by_{name} "
              + " ".join(f"{k}={counts[k]}" for k in sorted(counts)))
    if worst:
        print(f"COUNT over_longest_slot_max_ns={worst['compute_ns']} at {worst['family']} "
              f"{worst['profile']} Q={worst['q']} block={worst['block']} iter={worst['iter']}")
    print(f"COUNT over_shortest_slot={sum(over_min.values())} runs={len(over_min)}")

    if rows_out:
        over_max.sort(key=lambda r: -r["compute_ns"])
        with rows_out.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=ROW_COLUMNS, delimiter="\t",
                                    lineterminator="\n")
            writer.writeheader()
            writer.writerows(over_max)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except CheckFailed as failure:
        print(f"FAIL {failure}", file=sys.stderr)
        sys.exit(1)
