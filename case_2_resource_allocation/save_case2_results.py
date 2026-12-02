import csv
import math
import random
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from case_2_resource_allocation.dual_node_packing import (
    combined_upper_bound,
    exhaustive_three_way,
    random_dual_instance,
    sequential_greedy,
)
from case_2_resource_allocation.fractional_knapsak import fractional_greedy
from case_2_resource_allocation.hybrid_scheduling import hybrid_naive, hybrid_optimized
from case_2_resource_allocation.zero_one_knapsack import (
    dp_01,
    exhaustive_01,
    greedy_01,
    random_instance,
)

RESULTS = Path(__file__).resolve().parent.parent / "results"


def write_csv(name, header, rows):
    with open(RESULTS / name, "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)


def task_2_1():
    cases = [
        ("exercise table, W=100", [(60, 180), (50, 140), (50, 140), (30, 60), (40, 40)], 100),
        ("value-first counterexample, W=10", [(10, 60), (5, 50)], 10),
        ("lowest-weight counterexample, W=10", [(2, 2), (20, 200)], 10),
    ]
    rows = []
    for title, items, capacity in cases:
        values = [fractional_greedy(items, capacity, rule)[0] for rule in ("ratio", "value", "weight")]
        rows.append([title] + [f"{value:g}" for value in values])
    write_csv("case2_fractional_heuristics.csv", ["instance", "ratio", "value", "weight"], rows)


def task_2_2():
    rng = random.Random(1)
    m = 200
    tasks = [(rng.randint(1, 20), rng.randint(1, 100)) for _ in range(m)]
    rows = []
    for k in range(2, 13):
        jobs = [(rng.randint(1, 5), rng.randint(1, 100)) for _ in range(k)]
        start = time.perf_counter()
        _, _, slow_ops = hybrid_naive(jobs, tasks, 10 ** 6)
        slow_time = time.perf_counter() - start
        start = time.perf_counter()
        _, _, fast_ops = hybrid_optimized(jobs, tasks, 10 ** 6)
        fast_time = time.perf_counter() - start
        rows.append([k, m, slow_ops, fast_ops, f"{slow_time:.5f}", f"{fast_time:.5f}"])
    write_csv(
        "case2_hybrid_operations.csv",
        ["k", "m", "naive_ops", "optimized_ops", "naive_seconds", "optimized_seconds"],
        rows,
    )
    ks = [row[0] for row in rows]
    plt.figure(figsize=(7, 4.5))
    plt.plot(ks, [row[2] for row in rows], marker="o", label="Naive")
    plt.plot(ks, [row[3] for row in rows], marker="s", label="Optimized")
    plt.yscale("log")
    plt.xlabel("k (indivisible jobs)")
    plt.ylabel("operations (log scale)")
    plt.title("Task 2.2: hybrid scheduling operations, m = 200")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(RESULTS / "case2_hybrid_operations.png", dpi=150)
    plt.close()


def task_2_3():
    rng = random.Random(2026)
    rows = []
    gaps = []
    for number in range(1, 101):
        items, capacity = random_instance(rng, 12)
        best, _ = exhaustive_01(items, capacity)
        greedy, _ = greedy_01(items, capacity)
        gap = 100.0 * (best - greedy) / best if best else 0.0
        gaps.append(gap)
        rows.append([number, capacity, greedy, best, f"{gap:.4f}"])
    write_csv("case2_zero_one_stress.csv", ["instance", "capacity", "greedy", "optimum", "gap_percent"], rows)
    plt.figure(figsize=(7, 4.5))
    plt.hist(gaps, bins=20)
    plt.xlabel("optimality gap (%)")
    plt.ylabel("number of instances")
    plt.title("Task 2.3: ratio-greedy gap on 100 random 0/1 instances (n = 12)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(RESULTS / "case2_zero_one_stress.png", dpi=150)
    plt.close()

    rng = random.Random(11)
    rows = []
    for n in range(4, 21, 2):
        items, capacity = random_instance(rng, n)
        start = time.perf_counter()
        best, subsets = exhaustive_01(items, capacity)
        exhaustive_time = time.perf_counter() - start
        start = time.perf_counter()
        dp_best, cells = dp_01(items, capacity)
        dp_time = time.perf_counter() - start
        rows.append([n, capacity, subsets, cells, f"{exhaustive_time:.6f}", f"{dp_time:.6f}", best == dp_best])
    write_csv(
        "case2_dp_vs_exhaustive.csv",
        ["n", "capacity", "subsets", "dp_cells", "exhaustive_seconds", "dp_seconds", "same_optimum"],
        rows,
    )
    plt.figure(figsize=(7, 4.5))
    plt.plot([row[0] for row in rows], [float(row[4]) for row in rows], marker="o", label="Exhaustive 2^n")
    plt.plot([row[0] for row in rows], [float(row[5]) for row in rows], marker="s", label="DP O(nW)")
    plt.yscale("log")
    plt.xlabel("n (items)")
    plt.ylabel("seconds (log scale)")
    plt.title("Task 2.3: exhaustive search vs dynamic programming")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(RESULTS / "case2_dp_vs_exhaustive.png", dpi=150)
    plt.close()


def task_2_4():
    rng = random.Random(2026)
    rows = []
    for number in range(1, 101):
        items, w1, w2 = random_dual_instance(rng, 12)
        sequential = sequential_greedy(items, w1, w2)[0]
        best, _, _ = exhaustive_three_way(items, w1, w2)
        bound = combined_upper_bound(items, w1, w2)
        rows.append([number, w1, w2, sequential, best, f"{bound:.2f}"])
    write_csv(
        "case2_dual_node.csv",
        ["instance", "w1", "w2", "sequential", "optimum_3n", "upper_bound"],
        rows,
    )
    optimum = [row[4] for row in rows]
    plt.figure(figsize=(6, 6))
    plt.scatter(optimum, [row[3] for row in rows], s=18, label="Sequential greedy")
    plt.scatter(optimum, [float(row[5]) for row in rows], s=18, label="Upper bound W1+W2")
    top = max(float(row[5]) for row in rows)
    plt.plot([0, top], [0, top], linestyle="--", color="gray", label="y = optimum")
    plt.xlabel("3^n optimum")
    plt.ylabel("value")
    plt.title("Task 2.4: sequential heuristic and bound vs optimum")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(RESULTS / "case2_dual_node.png", dpi=150)
    plt.close()


def main():
    RESULTS.mkdir(exist_ok=True)
    task_2_1()
    task_2_2()
    task_2_3()
    task_2_4()
    for path in sorted(RESULTS.glob("case2_*")):
        print(path.name)


if __name__ == "__main__":
    main()