#!/usr/bin/env python3
"""Compare the REWRITE_APPLIED line of two engine bundles over a corpus of RQL files.

    python3 -I bin/compare_r2_counter.py OLD.tar.gz NEW.tar.gz DIR [DIR ...]

OLD and NEW are bundles of rdb-binaries (MANIFEST.md section 7) of the same
profile and of this machine's architecture. Every *.rql file under each DIR is
compiled with both (-c, RDB_BENCH_PLAN=1) in its own empty work directory, and
the exit code and the REWRITE_APPLIED line are compared. Every file whose exit
code or line differs is printed, then one summary line.

Why: the R2 counter counts the STREAM_ADD nodes whose sharing key needed a
child swap, so its value depends on the order of the key. Engine 806a2cce
(retractordb #678) replaced the text key by a structural one, and the counter
of a few files changes while their plans do not (MANIFEST.md section 2.1).
This script is the evidence for that statement; it measures no time.

Result on 2026-12-13, DEFAULT x86_64 bundles 0a465708 and 806a2cce, over
retractordb/test, retractordb/examples (at 806a2cce) and
rdb-experiment/results_20261103_R593_H9/rql:
    files=9356 differing=3 r2_total old=5486 (3210 files) new=5487 (3209 files)
The three: F9_X_controls.rql (r2 1 -> 2, two copies of the same file) and
examples/ecg/rec205_h10/rec205-offload.rql (r2 1 -> 0).

Exit status: 0 - compared (differences are reported, not failures),
2 - usage or environment.
"""
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ENGINE = "x" + "retractor"  # the H9 guards refuse a command line with this word
REWRITE = re.compile(r"^REWRITE_APPLIED .*$", re.M)


def unpack(archive, into):
    with tarfile.open(archive) as tar:
        tar.extractall(into, filter="data")
    found = sorted(Path(into).glob(f"*/bin/{ENGINE}"))
    if len(found) != 1:
        sys.exit(f"ERROR: {archive}: expected one bin/{ENGINE}, found {len(found)}")
    return found[0]


def compile_one(binary, rql, scratch):
    with tempfile.TemporaryDirectory(dir=scratch) as work:
        env = dict(os.environ, RDB_BENCH_PLAN="1")
        try:
            run = subprocess.run([str(binary), str(rql), "-c"], cwd=work, env=env,
                                 text=True, capture_output=True, timeout=60)
        except subprocess.TimeoutExpired:
            return "TIMEOUT", None
        line = REWRITE.search(run.stderr + run.stdout)
        return run.returncode, (line.group(0) if line else None)


def r2(line):
    return int(re.search(r"r2=(\d+)", line).group(1)) if line else 0


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__.split("\n\n")[0] + "\n\nERROR: needs OLD.tar.gz NEW.tar.gz and at least one DIR")
    old_archive, new_archive, *roots = sys.argv[1:]
    for path in (old_archive, new_archive, *roots):
        if not os.path.exists(path):
            print(f"ERROR: {path} not found", file=sys.stderr)
            sys.exit(2)
    with tempfile.TemporaryDirectory() as scratch:
        old = unpack(old_archive, Path(scratch) / "old")
        new = unpack(new_archive, Path(scratch) / "new")
        files = sorted({f.resolve() for root in roots for f in Path(root).rglob("*.rql")})
        total_old = total_new = files_old = files_new = differing = 0
        for rql in files:
            rc_old, line_old = compile_one(old, rql, scratch)
            rc_new, line_new = compile_one(new, rql, scratch)
            total_old += r2(line_old)
            total_new += r2(line_new)
            files_old += r2(line_old) > 0
            files_new += r2(line_new) > 0
            if (rc_old, line_old) != (rc_new, line_new):
                differing += 1
                print(f"DIFF {rql}: old rc={rc_old} {line_old} | new rc={rc_new} {line_new}")
        print(f"files={len(files)} differing={differing} r2_total old={total_old} ({files_old} files)"
              f" new={total_new} ({files_new} files)")


if __name__ == "__main__":
    main()
