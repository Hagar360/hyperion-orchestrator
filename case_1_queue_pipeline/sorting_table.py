import itertools
import math
import random

from common.harness import run
from case_1_queue_pipeline.sorting import insertion_sort, merge_sort, quick_sort, selection_sort

SORTS = {
    "insertion": insertion_sort,
    "selection": selection_sort,
    "merge": merge_sort,
    "quick (median-of-3)": quick_sort,
}
SMALL_SIZES = [4, 6, 8]
BIG_N = 10 ** 6
OPS_PER_SECOND = 10 ** 8
RATIO_SAMPLE = 2 ** 17


def exhaustive_counts(fn, n):
    counts = [run(fn, list(p))[1] for p in itertools.permutations(range(n))]
    return min(counts), sum(counts) / len(counts), max(counts)


def quick_ratio():
    a = random.sample(range(10 * RATIO_SAMPLE), RATIO_SAMPLE)
    return run(quick_sort, a)[1] / (RATIO_SAMPLE * math.log2(RATIO_SAMPLE))


def readable(seconds):
    if seconds < 1:
        return f"{seconds * 1000:.1f} ms"
    if seconds < 120:
        return f"{seconds:.1f} s"
    if seconds < 7200:
        return f"{seconds / 60:.1f} min"
    if seconds < 172800:
        return f"{seconds / 3600:.1f} h"
    return f"{seconds / 86400:.1f} days"


def estimates(ratio):
    n = BIG_N
    lg = math.log2(n)
    return [
        ("insertion best", n - 1),
        ("insertion average", n * (n - 1) / 4),
        ("insertion worst", n * (n - 1) / 2),
        ("selection (every case)", n * (n - 1) / 2),
        ("merge best", n * lg / 2),
        ("merge worst", n * lg - n + 1),
        ("quick average", ratio * n * lg),
        ("quick worst", n * (n - 1) / 2),
    ]


def main():
    print("Exact comparison counts over all n! inputs")
    print(f"{'n':>3}  {'sort':<20}{'best':>6}{'average':>10}{'worst':>7}")
    for n in SMALL_SIZES:
        for name, fn in SORTS.items():
            best, average, worst = exhaustive_counts(fn, n)
            print(f"{n:>3}  {name:<20}{best:>6}{average:>10.2f}{worst:>7}")
    ratio = quick_ratio()
    print()
    print(f"quick sort average measured at n=2^17: {ratio:.3f} * n * log2(n)")
    print(f"N = {BIG_N:,} at {OPS_PER_SECOND:,} comparisons per second")
    print(f"{'case':<26}{'comparisons':>18}  time")
    for name, ops in estimates(ratio):
        print(f"{name:<26}{ops:>18,.0f}  {readable(ops / OPS_PER_SECOND)}")


if __name__ == "__main__":
    main()