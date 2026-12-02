import math
import random
import time

from case_2_resource_allocation.hybrid_scheduling import hybrid_naive, hybrid_optimized

OPS_PER_SECOND = 1e8


def naive_estimate(k, m):
    return (2 ** k) * (m * math.log2(m) + m)


def optimized_estimate(k, m):
    return m * math.log2(m) + (2 ** k) * (math.log2(m) + 1)


def readable(seconds):
    if seconds < 60:
        return f"{seconds:.2f} s"
    if seconds < 3600:
        return f"{seconds / 60:.1f} min"
    if seconds < 86400:
        return f"{seconds / 3600:.1f} hours"
    if seconds < 365 * 86400:
        return f"{seconds / 86400:.1f} days"
    return f"{seconds / (365 * 86400):.1f} years"


def show_estimates():
    print("Estimated operation counts (1e8 ops/s):")
    print(f"{'k':>4} {'m':>8} {'naive ops':>14} {'naive time':>12} {'opt ops':>14} {'opt time':>12}")
    for k, m in [(20, 10 ** 5), (35, 10 ** 5)]:
        slow = naive_estimate(k, m)
        fast = optimized_estimate(k, m)
        print(
            f"{k:>4} {m:>8} {slow:>14.3e} {readable(slow / OPS_PER_SECOND):>12} "
            f"{fast:>14.3e} {readable(fast / OPS_PER_SECOND):>12}"
        )


def show_measured():
    print("\nMeasured vs estimated (m = 200, every subset feasible):")
    print(f"{'k':>4} {'naive ops':>12} {'naive est':>12} {'naive s':>9} {'opt ops':>10} {'opt est':>10} {'opt s':>9}")
    rng = random.Random(1)
    m = 200
    tasks = [(rng.randint(1, 20), rng.randint(1, 100)) for _ in range(m)]
    for k in (6, 8, 10, 12):
        jobs = [(rng.randint(1, 5), rng.randint(1, 100)) for _ in range(k)]
        capacity = 10 ** 6
        start = time.perf_counter()
        _, _, slow_ops = hybrid_naive(jobs, tasks, capacity)
        slow_time = time.perf_counter() - start
        start = time.perf_counter()
        _, _, fast_ops = hybrid_optimized(jobs, tasks, capacity)
        fast_time = time.perf_counter() - start
        print(
            f"{k:>4} {slow_ops:>12} {naive_estimate(k, m):>12.0f} {slow_time:>9.3f} "
            f"{fast_ops:>10} {optimized_estimate(k, m):>10.0f} {fast_time:>9.4f}"
        )


def main():
    show_estimates()
    show_measured()


if __name__ == "__main__":
    main()