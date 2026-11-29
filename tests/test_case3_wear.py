import pytest

from case_3_rack_combinatorics.wear import (
    blade_cost,
    build_rows,
    cost_from_simulation,
    costliest_blades,
    total_cost_closed_form,
    total_cost_sum,
)


@pytest.mark.parametrize("n", range(1, 31))
def test_closed_form_equals_summation(n):
    assert total_cost_closed_form(n) == total_cost_sum(n)


@pytest.mark.parametrize("n", range(1, 13))
def test_closed_form_equals_simulated_hanoi_cost(n):
    assert total_cost_closed_form(n) == cost_from_simulation(n)


@pytest.mark.parametrize("n", range(2, 21))
def test_cost_recurrence_c_n_equals_2c_n_minus_1_plus_n(n):
    assert total_cost_closed_form(n) == 2 * total_cost_closed_form(n - 1) + n


def test_costliest_blade_for_single_blade():
    assert costliest_blades(1) == [1]


@pytest.mark.parametrize("n", range(2, 21))
def test_blades_one_and_two_tie_for_highest_cost(n):
    assert costliest_blades(n) == [1, 2]
    assert blade_cost(1, n) == blade_cost(2, n) == 2 ** (n - 1)


def test_small_instance_by_hand():
    assert [blade_cost(i, 3) for i in (1, 2, 3)] == [4, 4, 3]
    assert total_cost_closed_form(3) == 11


def test_verification_table_matches_for_n_1_to_10():
    rows = build_rows(10)
    assert len(rows) == 10
    assert all(row[4] for row in rows)