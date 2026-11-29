import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common.harness import run
from case_3_rack_combinatorics.fibonacci import stages_dp, stages_naive

SIZES = [10, 20, 30, 40]
RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"


def benchmark():
    rows = []
    for n in SIZES:
        value_naive, ops_naive, secs_naive = run(stages_naive, n)
        value_dp, ops_dp, secs_dp = run(stages_dp, n)
        assert value_naive == value_dp
        rows.append((n, value_naive, ops_naive, secs_naive, ops_dp, secs_dp))
    return rows


def print_table(rows):
    print(f"{'n':>3}{'R(n)':>12}{'naive calls':>14}{'naive s':>11}{'dp ops':>8}{'dp s':>11}{'speedup':>12}")
    for n, value, ops_naive, secs_naive, ops_dp, secs_dp in rows:
        speedup = secs_naive / secs_dp if secs_dp > 0 else float("inf")
        print(f"{n:>3}{value:>12,}{ops_naive:>14,}{secs_naive:>11.6f}{ops_dp:>8}{secs_dp:>11.6f}{speedup:>12,.0f}")


def save_csv(rows):
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / "case3_fibonacci_benchmark.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "r_n", "naive_calls", "naive_seconds", "dp_ops", "dp_seconds"])
        writer.writerows(rows)
    return path


def save_plot(rows):
    ns = [r[0] for r in rows]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    axes[0].plot(ns, [r[2] for r in rows], marker="o", label="naive recursion")
    axes[0].plot(ns, [r[4] for r in rows], marker="o", label="iterative DP")
    axes[0].set_ylabel("basic operations (log scale)")
    axes[1].plot(ns, [r[3] for r in rows], marker="o", label="naive recursion")
    axes[1].plot(ns, [r[5] for r in rows], marker="o", label="iterative DP")
    axes[1].set_ylabel("seconds (log scale)")
    for ax in axes:
        ax.set_yscale("log")
        ax.set_xlabel("n")
        ax.set_xticks(ns)
        ax.legend()
        ax.grid(True, which="both", alpha=0.3)
    fig.tight_layout()
    path = RESULTS_DIR / "case3_fibonacci_benchmark.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def main():
    rows = benchmark()
    print_table(rows)
    print(save_csv(rows))
    print(save_plot(rows))


if __name__ == "__main__":
    main()