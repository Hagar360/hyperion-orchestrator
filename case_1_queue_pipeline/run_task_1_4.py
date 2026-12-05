import csv
import math
import random
from pathlib import Path

from common.harness import run
from case_1_queue_pipeline.merge_logs import strategy_a, strategy_b, strategy_c_stats

RESULTS = Path(__file__).resolve().parent.parent / "results"
SIZES = [1000, 10000, 100000]
SEED = 2026


def sorted_logs(n, m, rng):
    values = rng.sample(range(10 * (n + m)), n + m)
    batch = sorted(values[:m], reverse=True)
    master = sorted(values[m:], reverse=True)
    return master, batch


def regimes(n):
    return [("m = 5", 5), ("m = sqrt(n)", math.isqrt(n)), ("m = n", n)]


def measure(n, m, rng):
    master, batch = sorted_logs(n, m, rng)
    expected = sorted(master + batch, reverse=True)
    result_a, comparisons_a, _ = run(strategy_a, master, batch)
    result_b, comparisons_b, _ = run(strategy_b, master, batch)
    result_c, comparisons_c, moves_c = strategy_c_stats(master, batch)
    assert result_a == result_b == result_c == expected
    return comparisons_a, comparisons_b, comparisons_c, moves_c


def main():
    RESULTS.mkdir(exist_ok=True)
    rng = random.Random(SEED)
    rows = []
    print(f"{'n':>7} {'regime':<12} {'m':>7} {'A cmp':>10} {'B cmp':>9} {'B min':>7} {'B max':>8} {'C cmp':>8} {'C moves':>10}")
    for n in SIZES:
        for name, m in regimes(n):
            a, b, c_cmp, c_moves = measure(n, m, rng)
            b_min = min(n, m)
            b_max = n + m - 1
            assert b_min <= b <= b_max
            rows.append([n, name, m, a, b, b_min, b_max, c_cmp, c_moves])
            print(f"{n:>7} {name:<12} {m:>7} {a:>10} {b:>9} {b_min:>7} {b_max:>8} {c_cmp:>8} {c_moves:>10}")
    with open(RESULTS / "case1_merge_strategies.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["n", "regime", "m", "A_comparisons", "B_comparisons", "B_min", "B_max", "C_comparisons", "C_moves"])
        writer.writerows(rows)
    print("\nsaved results/case1_merge_strategies.csv")


if __name__ == "__main__":
    main()