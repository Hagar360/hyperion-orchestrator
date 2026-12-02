import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from case_2_resource_allocation.fractional_knapsak import fractional_greedy

VALUE_COUNTEREXAMPLE = ([(10, 60), (5, 50)], 10)
WEIGHT_COUNTEREXAMPLE = ([(2, 2), (20, 200)], 10)


def test_ratio_greedy_hand_example():
    items = [(10, 60), (20, 100), (30, 120)]
    total, _, _ = fractional_greedy(items, 50)
    assert total == pytest.approx(240)


def test_value_first_is_not_optimal():
    items, capacity = VALUE_COUNTEREXAMPLE
    best = fractional_greedy(items, capacity, "ratio")[0]
    other = fractional_greedy(items, capacity, "value")[0]
    assert best == pytest.approx(80)
    assert other == pytest.approx(60)


def test_lowest_weight_first_is_not_optimal():
    items, capacity = WEIGHT_COUNTEREXAMPLE
    best = fractional_greedy(items, capacity, "ratio")[0]
    other = fractional_greedy(items, capacity, "weight")[0]
    assert best == pytest.approx(100)
    assert other == pytest.approx(82)


def test_fractional_upper_bound_on_exercise_table():
    items = [(60, 180), (50, 140), (50, 140), (30, 60), (40, 40)]
    total, _, _ = fractional_greedy(items, 100)
    assert total == pytest.approx(292)


@pytest.mark.parametrize("seed", range(200))
def test_ratio_greedy_never_loses_to_other_heuristics(seed):
    rng = random.Random(seed)
    n = rng.randint(1, 15)
    items = [(rng.randint(1, 50), rng.randint(1, 100)) for _ in range(n)]
    capacity = rng.randint(1, 200)
    best = fractional_greedy(items, capacity, "ratio")[0]
    assert best >= fractional_greedy(items, capacity, "value")[0] - 1e-9
    assert best >= fractional_greedy(items, capacity, "weight")[0] - 1e-9


@pytest.mark.parametrize("n", [10, 100, 1000])
def test_comparison_count_is_n_log_n_scale(n):
    rng = random.Random(n)
    items = [(rng.randint(1, 50), rng.randint(1, 100)) for _ in range(n)]
    _, comparisons, _ = fractional_greedy(items, 10 ** 9)
    assert comparisons <= n * (n.bit_length() + 2) + n


def test_empty_items_and_zero_capacity():
    assert fractional_greedy([], 10)[0] == 0
    assert fractional_greedy([(5, 10)], 0)[0] == 0