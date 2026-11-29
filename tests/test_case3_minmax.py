import random

import pytest

from common.harness import run
from case_3_rack_combinatorics.minmax import minmax_dc, minmax_dc_pairs, minmax_scans

METHODS = [minmax_scans, minmax_dc, minmax_dc_pairs]
POWERS = [2 ** k for k in range(1, 11)]


def comparisons(method, n):
    return run(method, [random.random() for _ in range(n)])[1]


@pytest.mark.parametrize("method", METHODS)
@pytest.mark.parametrize("n", range(1, 70))
def test_methods_find_min_and_max(method, n):
    a = [random.randint(-20, 20) for _ in range(n)]
    assert run(method, a)[0] == (min(a), max(a))


@pytest.mark.parametrize("method", METHODS)
def test_special_inputs(method):
    for a in ([5], [3, 3, 3, 3], list(range(40)), list(range(40, 0, -1))):
        assert run(method, a)[0] == (min(a), max(a))


@pytest.mark.parametrize("n", range(1, 70))
def test_two_scans_use_2n_minus_2_comparisons(n):
    assert comparisons(minmax_scans, n) == 2 * n - 2


@pytest.mark.parametrize("n", [1] + POWERS)
def test_divide_and_conquer_with_two_comparisons_uses_2n_minus_2(n):
    assert comparisons(minmax_dc, n) == 2 * n - 2


@pytest.mark.parametrize("n", POWERS)
def test_pairwise_base_case_uses_3n_over_2_minus_2(n):
    assert comparisons(minmax_dc_pairs, n) == 3 * n // 2 - 2


@pytest.mark.parametrize("n", POWERS[1:])
def test_recurrence_c_n_equals_2c_n_over_2_plus_2(n):
    assert comparisons(minmax_dc, n) == 2 * comparisons(minmax_dc, n // 2) + 2


@pytest.mark.parametrize("n", POWERS[1:])
def test_pairwise_recurrence_with_base_c_2_equals_1(n):
    assert comparisons(minmax_dc_pairs, 2) == 1
    assert comparisons(minmax_dc_pairs, n) == 2 * comparisons(minmax_dc_pairs, n // 2) + 2


@pytest.mark.parametrize("n, scans, dc, pairs", [(8, 14, 14, 10), (16, 30, 30, 22), (1024, 2046, 2046, 1534)])
def test_required_table_values(n, scans, dc, pairs):
    assert comparisons(minmax_scans, n) == scans
    assert comparisons(minmax_dc, n) == dc
    assert comparisons(minmax_dc_pairs, n) == pairs


@pytest.mark.parametrize("method", METHODS)
def test_comparison_count_does_not_depend_on_data(method):
    n = 64
    sorted_count = run(method, list(range(n)))[1]
    reversed_count = run(method, list(range(n, 0, -1)))[1]
    random_count = comparisons(method, n)
    assert sorted_count == reversed_count == random_count