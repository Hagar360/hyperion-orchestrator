import math
import random

import pytest

from common.harness import run
from case_1_queue_pipeline.duplicates import (
    has_duplicate_brute_force,
    has_duplicate_sort_scan,
    make_digests,
)
from case_1_queue_pipeline.sorting import merge_sort

METHODS = [has_duplicate_brute_force, has_duplicate_sort_scan]


def ops(fn, a):
    return run(fn, a)[1]


@pytest.mark.parametrize("fn", METHODS)
@pytest.mark.parametrize("n", range(0, 60))
def test_matches_python_set_check(fn, n):
    a = [random.randint(0, 3 * n + 1) for _ in range(n)]
    assert run(fn, a)[0] == (len(set(a)) != len(a))


@pytest.mark.parametrize("fn", METHODS)
def test_input_is_not_modified(fn):
    a = make_digests(50, True)
    original = list(a)
    run(fn, a)
    assert a == original


@pytest.mark.parametrize("n", range(0, 60))
def test_brute_force_worst_case_is_n_choose_2(n):
    a = make_digests(n)
    summation = sum(n - i for i in range(1, n))
    assert ops(has_duplicate_brute_force, a) == n * (n - 1) // 2 == summation


def test_brute_force_stops_at_the_first_duplicate_pair():
    a = ["x", "x"] + make_digests(50)
    assert run(has_duplicate_brute_force, a)[0:2] == (True, 1)


@pytest.mark.parametrize("n", range(1, 80))
def test_sort_scan_cost_is_sort_plus_n_minus_1(n):
    a = make_digests(n)
    assert ops(has_duplicate_sort_scan, a) == ops(merge_sort, a) + n - 1


@pytest.mark.parametrize("k", range(1, 11))
def test_sort_scan_stays_below_n_log_n_for_powers_of_two(k):
    n = 2 ** k
    assert ops(has_duplicate_sort_scan, make_digests(n)) <= n * k


@pytest.mark.parametrize("n", range(7, 300))
def test_brute_force_worst_case_exceeds_n_log_n_from_n_7(n):
    assert n * (n - 1) // 2 > n * math.log2(n)


@pytest.mark.parametrize("n", [100, 200, 400, 1000])
def test_sort_scan_uses_far_fewer_comparisons_at_scale(n):
    a = make_digests(n)
    assert ops(has_duplicate_sort_scan, a) * 5 < ops(has_duplicate_brute_force, a)


@pytest.mark.parametrize("n", [10, 100])
def test_make_digests(n):
    a = make_digests(n)
    assert len(a) == len(set(a)) == n
    assert all(len(d) == 64 for d in a)
    assert a == make_digests(n)
    assert len(set(make_digests(n, True))) == n - 1