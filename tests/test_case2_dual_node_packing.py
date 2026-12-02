import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from case_2_resource_allocation.dual_node_packing import (
    combined_upper_bound,
    exhaustive_three_way,
    random_dual_instance,
    run_dual_experiment,
    sequential_greedy,
)

FAILING_ITEMS = [(4, 40), (10, 80), (7, 70), (10, 90)]
FAILING_W1 = 10
FAILING_W2 = 15


def dp_two_knapsacks(items, capacity_one, capacity_two):
    table = [[0] * (capacity_two + 1) for _ in range(capacity_one + 1)]
    for weight, value in items:
        for a in range(capacity_one, -1, -1):
            for b in range(capacity_two, -1, -1):
                best = table[a][b]
                if a >= weight:
                    best = max(best, table[a - weight][b] + value)
                if b >= weight:
                    best = max(best, table[a][b - weight] + value)
                table[a][b] = best
    return table[capacity_one][capacity_two]


def test_sequential_heuristic_underperforms_on_concrete_instance():
    sequential = sequential_greedy(FAILING_ITEMS, FAILING_W1, FAILING_W2)[0]
    best = exhaustive_three_way(FAILING_ITEMS, FAILING_W1, FAILING_W2)[0]
    bound = combined_upper_bound(FAILING_ITEMS, FAILING_W1, FAILING_W2)
    assert sequential == 110
    assert best == 210
    assert bound == pytest.approx(232)


@pytest.mark.parametrize("seed", range(100))
def test_ordering_sequential_le_exhaustive_le_bound(seed):
    rng = random.Random(seed)
    items, w1, w2 = random_dual_instance(rng, 9)
    sequential, first, second, _ = sequential_greedy(items, w1, w2)
    best, assignment, _ = exhaustive_three_way(items, w1, w2)
    bound = combined_upper_bound(items, w1, w2)
    assert sequential <= best <= bound + 1e-9
    assert best == dp_two_knapsacks(items, w1, w2)
    assert not set(first) & set(second)
    assert sum(items[i][0] for i in first) <= w1
    assert sum(items[i][0] for i in second) <= w2
    assert sum(items[i][0] for i, node in enumerate(assignment) if node == 0) <= w1
    assert sum(items[i][0] for i, node in enumerate(assignment) if node == 1) <= w2


def test_experiment_is_reproducible_and_consistent():
    first = run_dual_experiment(100, 12, 2026)
    assert first == run_dual_experiment(100, 12, 2026)
    assert 0 <= first["average_sequential_gap"] <= first["max_sequential_gap"] <= 100
    assert 0 <= first["average_bound_slack"] <= first["max_bound_slack"] <= 100