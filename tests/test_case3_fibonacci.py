from collections import Counter

import pytest

from common.harness import run
from case_3_rack_combinatorics.fibonacci import (
    call_tree_lines,
    fib,
    predicted_naive_calls,
    stages_dp,
    stages_naive,
)


def calls(n):
    return run(stages_naive, n)[1]


def test_first_values_of_r():
    values = [run(stages_naive, n)[0] for n in range(1, 11)]
    assert values == [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]


@pytest.mark.parametrize("n", range(1, 26))
def test_dp_matches_naive(n):
    assert run(stages_dp, n)[0] == run(stages_naive, n)[0]


@pytest.mark.parametrize("n", range(1, 26))
def test_naive_call_count_closed_form(n):
    assert calls(n) == predicted_naive_calls(n) == 2 * fib(n) - 1


@pytest.mark.parametrize("n", range(3, 21))
def test_call_count_recurrence(n):
    assert calls(n) == calls(n - 1) + calls(n - 2) + 1


def test_recursion_tree_for_n_6_has_15_calls():
    lines = call_tree_lines(6)
    assert len(lines) == 15
    assert calls(6) == 15


def test_overlapping_subproblems_in_n_6_tree():
    labels = Counter(line.strip() for line in call_tree_lines(6))
    assert labels["R(2)"] == 5
    assert labels["R(1)"] == 3
    assert labels["R(3)"] == 3
    assert labels["R(4)"] == 2
    assert len(labels) == 6


@pytest.mark.parametrize("n", range(3, 31))
def test_exponential_bounds_for_n_at_least_3(n):
    t = predicted_naive_calls(n)
    assert 2 ** (n / 2) <= t <= 2 ** n


@pytest.mark.parametrize("n", [1, 2])
def test_lower_bound_needs_base_cases_n_3_and_4(n):
    t = predicted_naive_calls(n)
    assert t < 2 ** (n / 2)
    assert t <= 2 ** n


@pytest.mark.parametrize("n", range(1, 60))
def test_dp_is_linear(n):
    assert run(stages_dp, n)[1] == max(n - 1, 1)