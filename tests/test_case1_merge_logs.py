import itertools
import math
import random

import pytest

from common.harness import run
from case_1_queue_pipeline.merge_logs import (
    strategy_a,
    strategy_b,
    strategy_c,
    strategy_c_stats,
)

STRATEGIES = [strategy_a, strategy_b, strategy_c]


def sorted_logs(n, m, low=0, high=60):
    master = sorted(random.sample(range(low, high), n), reverse=True)
    batch = sorted(random.sample(range(low, high), m), reverse=True)
    return master, batch


def interleavings(n, m):
    total = n + m
    for chosen in itertools.combinations(range(total), m):
        chosen_set = set(chosen)
        values = list(range(total - 1, -1, -1))
        batch = [v for i, v in enumerate(values) if i in chosen_set]
        master = [v for i, v in enumerate(values) if i not in chosen_set]
        yield master, batch


@pytest.mark.parametrize("fn", STRATEGIES)
@pytest.mark.parametrize("n", range(0, 15))
@pytest.mark.parametrize("m", range(0, 15))
def test_result_is_the_sorted_union(fn, n, m):
    master, batch = sorted_logs(n, m)
    assert run(fn, master, batch)[0] == sorted(master + batch, reverse=True)


@pytest.mark.parametrize("fn", STRATEGIES)
def test_inputs_are_not_modified(fn):
    master, batch = sorted_logs(20, 7)
    master_copy, batch_copy = list(master), list(batch)
    run(fn, master, batch)
    assert master == master_copy and batch == batch_copy


@pytest.mark.parametrize("n", range(1, 7))
@pytest.mark.parametrize("m", range(1, 7))
def test_two_pointer_merge_min_and_max_comparisons(n, m):
    counts = [run(strategy_b, master, batch)[1] for master, batch in interleavings(n, m)]
    assert min(counts) == min(n, m)
    assert max(counts) == n + m - 1


@pytest.mark.parametrize("n, m", [(0, 5), (5, 0), (0, 0)])
def test_two_pointer_merge_with_an_empty_side_needs_no_comparisons(n, m):
    master, batch = sorted_logs(n, m)
    assert run(strategy_b, master, batch)[1] == 0


@pytest.mark.parametrize("n, m", [(10, 3), (3, 10), (7, 7)])
def test_two_pointer_best_cases_by_hand(n, m):
    high_n = list(range(1000, 1000 - n, -1))
    high_m = list(range(1000, 1000 - m, -1))
    low_n = list(range(n, 0, -1))
    low_m = list(range(m, 0, -1))
    assert run(strategy_b, high_n, low_m)[1] == n
    assert run(strategy_b, high_m, low_n)[1] == m


def test_hand_example_from_the_exercise_table():
    master = [90, 80, 70, 60, 50, 40, 30, 20]
    batch = [85, 55, 25]
    assert [run(f, master, batch)[1] for f in STRATEGIES] == [21, 10, 11]
    assert strategy_c_stats(master, batch)[1:] == (11, 12)


@pytest.mark.parametrize("n, m", [(1000, 5), (1000, 31), (1000, 1000), (4096, 64)])
def test_binary_insertion_comparisons_are_logarithmic(n, m):
    master, batch = sorted_logs(n, m, 0, 100000)
    _, comparisons, _ = strategy_c_stats(master, batch)
    assert comparisons <= m * math.ceil(math.log2(n + m))


@pytest.mark.parametrize("n, m", [(1000, 5), (1000, 31)])
def test_binary_insertion_moves_depend_on_where_elements_land(n, m):
    master = list(range(2000, 2000 - n, -1))
    smaller = list(range(m, 0, -1))
    larger = list(range(5000 + m, 5000, -1))
    assert strategy_c_stats(master, smaller)[2] == 0
    assert strategy_c_stats(master, larger)[2] >= n * m


@pytest.mark.parametrize("n, m", [(1000, 5), (1000, 31), (1000, 1000)])
def test_re_sorting_costs_far_more_than_merging(n, m):
    master, batch = sorted_logs(n, m, 0, 100000)
    assert run(strategy_a, master, batch)[1] > 3 * run(strategy_b, master, batch)[1]


@pytest.mark.parametrize("n", [100, 1000])
def test_merge_beats_binary_insertion_in_moves_when_m_is_sqrt_n(n):
    m = math.isqrt(n)
    master, batch = sorted_logs(n, m, 0, 100000)
    _, _, moves = strategy_c_stats(master, batch)
    assert moves > 2 * (n + m) / 2