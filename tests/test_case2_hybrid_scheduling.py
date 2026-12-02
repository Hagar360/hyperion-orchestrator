import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from case_2_resource_allocation.hybrid_scheduling import hybrid_naive, hybrid_optimized

JOBS = [(60, 180), (50, 140), (50, 140)]
TASKS = [(30, 60), (40, 40)]


@pytest.mark.parametrize("solver", [hybrid_naive, hybrid_optimized])
def test_exercise_table_optimum_is_280(solver):
    best, mask, _ = solver(JOBS, TASKS, 100)
    assert best == pytest.approx(280)
    assert mask == 0b110


@pytest.mark.parametrize("solver", [hybrid_naive, hybrid_optimized])
def test_zero_capacity_gives_zero(solver):
    assert solver(JOBS, TASKS, 0)[0] == 0


@pytest.mark.parametrize("solver", [hybrid_naive, hybrid_optimized])
def test_no_indivisible_jobs_reduces_to_fractional_greedy(solver):
    best, _, _ = solver([], [(10, 60), (20, 100), (30, 120)], 50)
    assert best == pytest.approx(240)


@pytest.mark.parametrize("seed", range(100))
def test_both_versions_agree(seed):
    rng = random.Random(seed)
    k = rng.randint(0, 8)
    m = rng.randint(1, 15)
    jobs = [(rng.randint(1, 40), rng.randint(1, 100)) for _ in range(k)]
    tasks = [(rng.randint(1, 40), rng.randint(1, 100)) for _ in range(m)]
    capacity = rng.randint(1, 150)
    slow = hybrid_naive(jobs, tasks, capacity)
    fast = hybrid_optimized(jobs, tasks, capacity)
    assert slow[0] == pytest.approx(fast[0])


def test_optimized_uses_far_fewer_operations():
    rng = random.Random(7)
    jobs = [(rng.randint(1, 20), rng.randint(1, 100)) for _ in range(10)]
    tasks = [(rng.randint(1, 20), rng.randint(1, 100)) for _ in range(500)]
    slow = hybrid_naive(jobs, tasks, 150)
    fast = hybrid_optimized(jobs, tasks, 150)
    assert fast[2] * 20 < slow[2]