import math
import random

import pytest

from common.harness import run
from case_1_queue_pipeline.adaptive import adaptive_sort, nearly_sorted
from case_1_queue_pipeline.sorting import insertion_sort, merge_sort


def budget(n):
    return n * math.ceil(math.log2(n))


def ops(fn, a):
    return run(fn, a)[1]


@pytest.mark.parametrize("n", range(0, 60))
def test_sorts_random_input_in_descending_order(n):
    a = [random.randint(0, 25) for _ in range(n)]
    assert run(adaptive_sort, a)[0] == sorted(a, reverse=True)


@pytest.mark.parametrize("k", [0, 1, 2, 3, 5, 10, 50, 300])
@pytest.mark.parametrize("n", [100, 1000])
def test_sorts_nearly_sorted_input_and_keeps_the_original(n, k):
    a = nearly_sorted(n, min(k, n), seed=3)
    original = list(a)
    assert run(adaptive_sort, a)[0] == sorted(a, reverse=True)
    assert a == original


@pytest.mark.parametrize("n", range(2, 80))
def test_already_sorted_input_costs_n_minus_1(n):
    assert ops(adaptive_sort, list(range(n, 0, -1))) == n - 1


@pytest.mark.parametrize("seed", range(10))
@pytest.mark.parametrize("k", [0, 1, 2, 3, 10, 30, 100])
def test_cost_is_insertion_within_budget_otherwise_budget_plus_merge(k, seed):
    n = 500
    a = nearly_sorted(n, k, seed=seed)
    insertion = ops(insertion_sort, a)
    adaptive = ops(adaptive_sort, a)
    if insertion <= budget(n):
        assert adaptive == insertion
    else:
        assert adaptive == budget(n) + 1 + ops(merge_sort, a)


@pytest.mark.parametrize("n", [64, 256, 1000])
def test_worst_input_stays_within_twice_n_log_n(n):
    a = list(range(1, n + 1))
    assert ops(adaptive_sort, a) <= budget(n) + 1 + n * math.ceil(math.log2(n))
    assert ops(adaptive_sort, a) < ops(insertion_sort, a)


@pytest.mark.parametrize("seed", range(10))
@pytest.mark.parametrize("k", [0, 1, 2, 3])
def test_few_misplaced_jobs_beat_merge_sort(k, seed):
    a = nearly_sorted(1000, k, seed=seed)
    assert ops(adaptive_sort, a) < ops(merge_sort, a)


@pytest.mark.parametrize("seed", range(5))
def test_adaptive_never_much_worse_than_merge_sort(seed):
    a = [random.random() for _ in range(1000)]
    assert ops(adaptive_sort, a) <= budget(1000) + 1 + ops(merge_sort, a)


def test_nearly_sorted_generator():
    for k in (0, 1, 5, 20):
        a = nearly_sorted(200, k, seed=7)
        assert sorted(a) == list(range(1, 201))
        assert a == nearly_sorted(200, k, seed=7)
    assert nearly_sorted(50, 0) == list(range(50, 0, -1))