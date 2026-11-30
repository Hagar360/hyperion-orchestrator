import math
import random

import pytest

from common.harness import run
from case_1_queue_pipeline.search import (
    binary_search_iterative,
    binary_search_recursive,
    linear_search,
    make_registry,
    recursive_stats,
)


def all_targets(n):
    return range(-1, 2 * n + 2)


def worst_comparisons(n):
    a = make_registry(n)
    return max(run(binary_search_iterative, a, t)[1] for t in all_targets(n))


def worst_calls(n):
    a = make_registry(n)
    return max(recursive_stats(a, t)[2] for t in all_targets(n))


@pytest.mark.parametrize("n", range(0, 60))
def test_all_three_searches_find_the_same_index(n):
    a = make_registry(n)
    for t in all_targets(n):
        expected = t // 2 if t % 2 == 0 and 0 <= t < 2 * n else -1
        assert run(linear_search, a, t)[0] == expected
        assert run(binary_search_iterative, a, t)[0] == expected
        assert recursive_stats(a, t)[0] == expected


def test_default_arguments_of_recursive_search():
    a = make_registry(20)
    assert run(binary_search_recursive, a, 14)[0:2] == (7, run(binary_search_iterative, a, 14)[1])


@pytest.mark.parametrize("n", range(1, 40))
def test_linear_search_costs(n):
    a = make_registry(n)
    for i in range(n):
        assert run(linear_search, a, 2 * i)[1] == i + 1
    assert run(linear_search, a, 1)[1] == n


@pytest.mark.parametrize("n", range(1, 200))
def test_binary_search_worst_case_is_floor_log2_n_plus_1(n):
    assert worst_comparisons(n) == math.floor(math.log2(n)) + 1


@pytest.mark.parametrize("n", range(1, 120))
def test_iterative_and_recursive_use_the_same_comparisons(n):
    a = make_registry(n)
    for t in all_targets(n):
        assert run(binary_search_iterative, a, t)[1] == recursive_stats(a, t)[1]


@pytest.mark.parametrize("n", range(1, 120))
def test_recursive_calls_include_the_base_case_when_not_found(n):
    a = make_registry(n)
    for t in all_targets(n):
        index, comparisons, calls = recursive_stats(a, t)
        assert calls == comparisons + (1 if index == -1 else 0)


@pytest.mark.parametrize("n", range(1, 200))
def test_recursive_worst_case_calls_is_floor_log2_n_plus_2(n):
    assert worst_calls(n) == math.floor(math.log2(n)) + 2


@pytest.mark.parametrize("n", range(1, 200))
def test_comparison_recurrence_t_n_equals_t_n_over_2_plus_1(n):
    previous = worst_comparisons(n // 2) if n >= 2 else 0
    assert worst_comparisons(n) == previous + 1


@pytest.mark.parametrize("n", range(1, 200))
def test_call_recurrence_with_base_case_c_0_equals_1(n):
    previous = worst_calls(n // 2) if n >= 2 else 1
    assert worst_calls(n) == previous + 1


def test_one_million_registry():
    a = make_registry(10 ** 6)
    assert run(linear_search, a, 1)[1] == 10 ** 6
    assert run(binary_search_iterative, a, 1)[1] == 20
    assert recursive_stats(a, 1) == (-1, 20, 21)
    assert recursive_stats(a, 2 * 524288)[0] == 524288


def test_empty_registry():
    assert run(linear_search, [], 3)[0:2] == (-1, 0)
    assert run(binary_search_iterative, [], 3)[0:2] == (-1, 0)
    assert recursive_stats([], 3) == (-1, 0, 1)