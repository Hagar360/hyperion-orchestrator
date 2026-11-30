import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common.harness import run
from case_1_queue_pipeline.duplicates import (
    has_duplicate_brute_force,
    has_duplicate_sort_scan,
    make_digests,
)

SIZES = list(range(2, 301))
SHOWN = [4, 8, 16, 32, 64, 128, 256]
REPEATS = 7
RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"


def measure(fn, a):
    best = None
    ops = 0
    for _ in range(REPEATS):
        _, ops, secs = run(fn, a)
        best = secs if best is None else min(best, secs)
    return ops, best


def benchmark():
    rows = []
    for n in SIZES:
        a = make_digests(n)
        ops_brute, secs_brute = measure(has_duplicate_brute_force, a)
        ops_sort, secs_sort = measure(has_duplicate_sort_scan, a)
        rows.append((n, ops_brute, secs_brute, ops_sort, secs_sort))
    return rows


def crossover(rows, brute_index, sort_index):
    n0 = None
    for row in reversed(rows):
        if row[sort_index] < row[brute_index]:
            n0 = row[0]
        else:
            break
    return n0


def save_csv(rows):
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / "case1_duplicates_crossover.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "brute_comparisons", "brute_seconds", "sort_scan_comparisons", "sort_scan_seconds"])
        writer.writerows(rows)
    return path


def save_plot(rows, n0_comparisons, n0_time):
    ns = [r[0] for r in rows]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    axes[0].plot(ns, [r[1] for r in rows], label="brute force")
    axes[0].plot(ns, [r[3] for r in rows], label="sort then scan")
    axes[0].set_ylabel("comparisons")
    axes[0].axvline(n0_comparisons, color="gray", linestyle="--", label=f"N0 = {n0_comparisons}")
    axes[1].plot(ns, [r[2] * 1e6 for r in rows], label="brute force")
    axes[1].plot(ns, [r[4] * 1e6 for r in rows], label="sort then scan")
    axes[1].set_ylabel("time (microseconds)")
    if n0_time is not None:
        axes[1].axvline(n0_time, color="gray", linestyle="--", label=f"N0 = {n0_time}")
    for ax in axes:
        ax.set_xlabel("number of checkpoints n")
        ax.legend()
        ax.grid(True, alpha=0.3)
    fig.tight_layout()
    path = RESULTS_DIR / "case1_duplicates_crossover.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def main():
    rows = benchmark()
    n0_comparisons = crossover(rows, 1, 3)
    n0_time = crossover(rows, 2, 4)
    print(f"{'n':>5}{'brute cmp':>11}{'sort cmp':>10}{'brute us':>11}{'sort us':>10}")
    by_n = {r[0]: r for r in rows}
    for n in SHOWN:
        _, ob, sb, os_, ss = by_n[n]
        print(f"{n:>5}{ob:>11}{os_:>10}{sb * 1e6:>11.1f}{ss * 1e6:>10.1f}")
    print(f"crossover N0 by comparisons: {n0_comparisons}")
    print(f"crossover N0 by time on this machine: {n0_time}")
    print(save_csv(rows))
    print(save_plot(rows, n0_comparisons, n0_time))


if __name__ == "__main__":
    main()