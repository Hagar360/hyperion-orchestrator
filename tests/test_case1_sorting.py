import itertools
import math
import random

import pytest

from common.harness import Counter, run
from case_1_queue_pipeline.sorting import (
    insertion_sort,
    median_of_three,
    merge,
    merge_sort,
    quick_sort,
    selection_sort,
)

SORTS = [insertion_sort, selection_sort, merge_sort, quick_sort]
POWERS = [2 ** k for k in range(1, 9)]


def comparisons(fn, a):
    return run(fn, a)[1]


def merge_worst_case_input(values):
    if len(values) <= 1:
        return list(values)
    return merge_worst_case_input(values[0::2]) + merge_worst_case_input(values[1::2])


@pytest.mark.parametrize("fn", SORTS)
@pytest.mark.parametrize("n", range(0, 60))
def test_sorts_in_descending_order(fn, n):
    a = [random.randint(0, 25) for _ in range(n)]
    assert run(fn, a)[0] == sorted(a, reverse=True)


@pytest.mark.parametrize("fn", SORTS)
def test_special_inputs_and_input_is_not_modified(fn):
    for a in ([], [4], [7] * 50, list(range(100)), list(range(100, 0, -1))):
        original = list(a)
        assert run(fn, a)[0] == sorted(a, reverse=True)
        assert a == original


@pytest.mark.parametrize("n", range(2, 40))
def test_insertion_best_and_worst_case(n):
    assert comparisons(insertion_sort, list(range(n, 0, -1))) == n - 1
    assert comparisons(insertion_sort, list(range(1, n + 1))) == n * (n - 1) // 2


@pytest.mark.parametrize("n", range(2, 40))
def test_selection_always_n_choose_2(n):
    for a in (list(range(n)), list(range(n, 0, -1)), random.sample(range(1000), n)):
        assert comparisons(selection_sort, a) == n * (n - 1) // 2


@pytest.mark.parametrize("n", POWERS)
def test_merge_sort_best_case_is_half_n_log_n(n):
    k = int(math.log2(n))
    assert comparisons(merge_sort, list(range(n, 0, -1))) == n * k // 2
    assert comparisons(merge_sort, list(range(1, n + 1))) == n * k // 2


@pytest.mark.parametrize("n", POWERS)
def test_merge_sort_worst_case_is_n_log_n_minus_n_plus_1(n):
    k = int(math.log2(n))
    worst = merge_worst_case_input(list(range(n, 0, -1)))
    assert comparisons(merge_sort, worst) == n * k - n + 1


@pytest.mark.parametrize("n", POWERS)
def test_merge_sort_random_input_stays_between_best_and_worst(n):
    k = int(math.log2(n))
    for _ in range(5):
        count = comparisons(merge_sort, random.sample(range(10 * n), n))
        assert n * k // 2 <= count <= n * k - n + 1


def test_merge_of_two_sorted_halves():
    out, ops, _ = run(lambda a, c: merge(a[0], a[1], c), ([9, 7, 5], [8, 6, 4, 2]))
    assert out == [9, 8, 7, 6, 5, 4, 2]
    assert ops == 5


@pytest.mark.parametrize("triple", list(itertools.permutations([10, 20, 30])))
def test_median_of_three_picks_the_median(triple):
    c = Counter()
    index = median_of_three(list(triple), 0, 1, 2, c)
    assert triple[index] == 20
    assert c.ops in (2, 3)


@pytest.mark.parametrize("n", [256, 1024])
def test_quick_sort_with_median_of_three_handles_sorted_input(n):
    limit = 2 * n * math.log2(n)
    assert comparisons(quick_sort, list(range(n))) < limit
    assert comparisons(quick_sort, list(range(n, 0, -1))) < limit