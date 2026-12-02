import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from case_2_resource_allocation.zero_one_knapsack import (
    dp_01,
    exhaustive_01,
    fractional_bound,
    greedy_01,
    random_instance,
    run_experiment,
)

COUNTEREXAMPLE = ([(10, 60), (20, 100), (30, 120)], 50)


def test_counterexample_greedy_fails_on_zero_one():
    items, capacity = COUNTEREXAMPLE
    assert fractional_bound(items, capacity) == pytest.approx(240)
    assert greedy_01(items, capacity)[0] == 160
    assert exhaustive_01(items, capacity)[0] == 220
    assert dp_01(items, capacity)[0] == 220


@pytest.mark.parametrize("seed", range(100))
def test_dp_matches_exhaustive_and_bounds_hold(seed):
    rng = random.Random(seed)
    items, capacity = random_instance(rng, 12)
    best, _ = exhaustive_01(items, capacity)
    assert dp_01(items, capacity)[0] == best
    assert greedy_01(items, capacity)[0] <= best
    assert best <= fractional_bound(items, capacity) + 1e-9


def test_exhaustive_checks_two_to_the_n_subsets():
    items = [(3, 4)] * 10
    assert exhaustive_01(items, 15)[1] == 2 ** 10 - 1


def test_experiment_report_is_consistent_and_reproducible():
    first = run_experiment(100, 12, 2026)
    second = run_experiment(100, 12, 2026)
    assert first == second
    assert first["instances"] == 100
    assert 0 <= first["optimal_percent"] <= 100
    assert 0 <= first["average_gap"] <= first["max_gap"] <= 100