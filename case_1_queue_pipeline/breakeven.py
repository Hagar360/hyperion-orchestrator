import math
import random
import sys

from common.harness import run
from case_1_queue_pipeline.search import binary_search_iterative, linear_search
from case_1_queue_pipeline.sorting import merge_sort

N = 10 ** 6
QUERIES = 200


def analytic_breakeven(sort_cost, linear_cost, binary_cost):
    return math.ceil(sort_cost / (linear_cost - binary_cost))


def first_breakeven(sort_cost, linear_costs, binary_costs):
    linear_total = 0
    binary_total = sort_cost
    for q, (lin, binary) in enumerate(zip(linear_costs, binary_costs), start=1):
        linear_total += lin
        binary_total += binary
        if binary_total <= linear_total:
            return q
    return None


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else N
    rng = random.Random(1)
    ids = [2 * i for i in range(n)]
    rng.shuffle(ids)
    position = {value: index for index, value in enumerate(ids)}

    negated, sort_ops, _ = run(merge_sort, [-x for x in ids])
    registry = [-x for x in negated]
    assert registry == sorted(ids)

    theory_sort = n * math.log2(n)
    print(f"N = {n:,}")
    print(f"sort cost: theory N*log2(N) = {theory_sort:,.0f}, measured merge sort = {sort_ops:,}")

    present = [rng.choice(ids) for _ in range(QUERIES)]
    missing = [2 * rng.randrange(n) + 1 for _ in range(QUERIES)]

    for value in present[:3]:
        assert run(linear_search, ids, value)[1] == position[value] + 1

    worst_binary = math.floor(math.log2(n)) + 1
    print()
    print(f"worst case per query: linear {n:,}, binary {worst_binary}")
    print(f"  analytic break-even (theory sort cost): q >= {analytic_breakeven(theory_sort, n, worst_binary)}")
    print(f"  analytic break-even (measured sort cost): q >= {analytic_breakeven(sort_ops, n, worst_binary)}")

    linear_present = [position[value] + 1 for value in present]
    binary_present = [run(binary_search_iterative, registry, value)[1] for value in present]
    linear_missing = [n] * QUERIES
    binary_missing = [run(binary_search_iterative, registry, value)[1] for value in missing]

    avg_linear = sum(linear_present) / QUERIES
    avg_binary = sum(binary_present) / QUERIES
    print()
    print(f"queries for existing IDs: average linear {avg_linear:,.0f}, average binary {avg_binary:.2f}")
    print(f"  analytic break-even (theory sort cost): q >= {analytic_breakeven(theory_sort, (n + 1) / 2, avg_binary)}")
    print(f"  analytic break-even (measured sort cost): q >= {analytic_breakeven(sort_ops, (n + 1) / 2, avg_binary)}")
    print(f"  measured break-even (measured sort cost): q = {first_breakeven(sort_ops, linear_present, binary_present)}")

    print()
    print(f"queries for missing IDs: linear {n:,}, average binary {sum(binary_missing) / QUERIES:.2f}")
    print(f"  measured break-even (measured sort cost): q = {first_breakeven(sort_ops, linear_missing, binary_missing)}")


if __name__ == "__main__":
    main()