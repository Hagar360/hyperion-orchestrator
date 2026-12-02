import random
import time

from case_2_resource_allocation.zero_one_knapsack import (
    dp_01,
    exhaustive_01,
    fractional_bound,
    greedy_01,
    random_instance,
    run_experiment,
)


def show_counterexample():
    items = [(10, 60), (20, 100), (30, 120)]
    capacity = 50
    print(f"Counterexample: items (weight, value) = {items}, W = {capacity}")
    print(f"  fractional optimum : {fractional_bound(items, capacity):g}")
    print(f"  ratio-greedy 0/1   : {greedy_01(items, capacity)[0]}")
    print(f"  true 0/1 optimum   : {exhaustive_01(items, capacity)[0]}")


def show_experiment():
    report = run_experiment(100, 12, 2026)
    print(f"\nStress test: {report['instances']} random instances, n = 12")
    print(f"  greedy finds the true optimum : {report['optimal_percent']:.1f}%")
    print(f"  average optimality gap        : {report['average_gap']:.2f}%")
    print(f"  maximum observed gap          : {report['max_gap']:.2f}%")


def show_tradeoff():
    print("\nExhaustive 2^n vs DP O(nW):")
    print(f"{'n':>4} {'W':>6} {'subsets':>10} {'exh s':>9} {'DP cells':>10} {'DP s':>9} {'same':>6}")
    rng = random.Random(11)
    for n in (12, 16, 20):
        items, capacity = random_instance(rng, n)
        start = time.perf_counter()
        best, subsets = exhaustive_01(items, capacity)
        exhaustive_time = time.perf_counter() - start
        start = time.perf_counter()
        dp_best, cells = dp_01(items, capacity)
        dp_time = time.perf_counter() - start
        print(
            f"{n:>4} {capacity:>6} {subsets:>10} {exhaustive_time:>9.3f} "
            f"{cells:>10} {dp_time:>9.5f} {str(best == dp_best):>6}"
        )
    items = [(rng.randint(5, 40), rng.randint(10, 100)) for _ in range(100)]
    start = time.perf_counter()
    _, cells = dp_01(items, 1000)
    elapsed = time.perf_counter() - start
    print(f"  DP alone at n = 100, W = 1000: {cells} cells in {elapsed:.4f} s (2^100 subsets is impossible)")


def main():
    show_counterexample()
    show_experiment()
    show_tradeoff()


if __name__ == "__main__":
    main()