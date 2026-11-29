from collections import Counter

import pytest

from common.harness import run
from case_3_rack_combinatorics.hanoi import hanoi, total_moves, transfer_seconds


def solve(n):
    moves = []
    _, ops, _ = run(hanoi, n, "A", "C", "B", moves)
    return moves, ops


@pytest.mark.parametrize("n", range(0, 13))
def test_move_count_is_two_to_the_n_minus_one(n):
    moves, ops = solve(n)
    assert len(moves) == ops == total_moves(n) == 2 ** n - 1


@pytest.mark.parametrize("n", range(1, 13))
def test_recurrence_m_n_equals_2m_n_minus_1_plus_1(n):
    assert total_moves(n) == 2 * total_moves(n - 1) + 1


@pytest.mark.parametrize("n", range(1, 11))
def test_every_move_is_legal_and_ends_on_rack_c(n):
    moves, _ = solve(n)
    racks = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    for blade, source, target in moves:
        assert racks[source][-1] == blade
        racks[source].pop()
        assert not racks[target] or racks[target][-1] > blade
        racks[target].append(blade)
    assert racks["A"] == [] and racks["B"] == []
    assert racks["C"] == list(range(n, 0, -1))


@pytest.mark.parametrize("n", range(1, 11))
def test_blade_i_moves_two_to_the_n_minus_i_times(n):
    moves, _ = solve(n)
    counts = Counter(blade for blade, _, _ in moves)
    for i in range(1, n + 1):
        assert counts[i] == 2 ** (n - i)
    assert sum(counts.values()) == 2 ** n - 1


@pytest.mark.parametrize("n, seconds", [(5, 1395), (10, 46035), (20, 47185875)])
def test_transfer_time_at_45_seconds_per_move(n, seconds):
    assert transfer_seconds(n) == seconds