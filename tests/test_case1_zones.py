import math
import random

import pytest

from common.harness import run
from case_1_queue_pipeline.sorting import merge_sort
from case_1_queue_pipeline.zones import two_zone_sort

POWERS = [2 ** k for k in range(1, 11)]


def worst_case_input(values):
    if len(values) <= 1:
        return list(values)
    return worst_case_input(values[0::2]) + worst_case_input(values[1::2])


def worst(n):
    return worst_case_input(list(range(n, 0, -1)))


def zones(a):
    (merged, critical), ops, _ = run(two_zone_sort, a)
    return merged, ops, critical


@pytest.mark.parametrize("n", range(0, 60))
def test_result_is_sorted_in_descending_order(n):
    a = [random.randint(0, 25) for _ in range(n)]
    assert zones(a)[0] == sorted(a, reverse=True)


@pytest.mark.parametrize("n", range(0, 60))
def test_total_work_equals_single_machine_merge_sort(n):
    a = [random.random() for _ in range(n)]
    assert zones(a)[1] == run(merge_sort, a)[1]


@pytest.mark.parametrize("n", POWERS)
def test_worst_case_total_is_n_log_n_minus_n_plus_1(n):
    assert zones(worst(n))[1] == n * int(math.log2(n)) - n + 1


@pytest.mark.parametrize("n", POWERS[1:])
def test_recurrence_c_n_equals_2c_n_over_2_plus_n_minus_1(n):
    assert zones(worst(n))[1] == 2 * zones(worst(n // 2))[1] + n - 1


@pytest.mark.parametrize("n", POWERS[1:])
def test_worst_case_critical_path_is_one_zone_plus_final_merge(n):
    half = n // 2
    zone_worst = half * int(math.log2(half)) - half + 1
    assert zones(worst(n))[2] == zone_worst + n - 1


@pytest.mark.parametrize("n", POWERS[1:])
def test_parallel_zones_are_faster_than_one_machine(n):
    a = worst(n)
    _, total, critical = zones(a)
    assert critical < total


def test_hand_example():
    merged, ops, critical = zones(list(range(1, 9)))
    assert merged == [8, 7, 6, 5, 4, 3, 2, 1]
    assert (ops, critical) == (12, 8)


def test_empty_and_single_queue():
    assert zones([]) == ([], 0, 0)
    assert zones([5]) == ([5], 0, 0)