import pytest

from common.harness import OpLimitExceeded, run
from case_4_code_audit import fragments as fr

SIZES = [1, 2, 3, 5, 8, 16, 31, 64, 100]


def ops(fn, n):
    return run(fn, n)[1]


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def w4(n):
    if n <= 1:
        return 0
    return n + 2 * w4(n // 2)


def w6(n):
    if n <= 1:
        return 0
    return n * n + w6(n // 3)


@pytest.mark.parametrize("n", SIZES)
def test_f1_quadratic_sum(n):
    assert ops(fr.f1, n) == n * (n + 1) // 2


@pytest.mark.parametrize("n", SIZES)
def test_f2_linear(n):
    assert ops(fr.f2, n) == 2 * n - bin(n).count("1")


@pytest.mark.parametrize("n", SIZES)
def test_f3_n_log_n(n):
    assert ops(fr.f3, n) == n * n.bit_length()


@pytest.mark.parametrize("n", SIZES)
def test_f4_recurrence(n):
    assert ops(fr.f4, n) == w4(n)


@pytest.mark.parametrize("k", range(1, 11))
def test_f4_closed_form_power_of_two(k):
    n = 2 ** k
    assert ops(fr.f4, n) == n * k


@pytest.mark.parametrize("n", range(0, 15))
def test_f5_exponential_calls(n):
    assert ops(fr.f5, n) == 2 ** (n + 1) - 1
    assert ops(fr.f5_fixed, n) == 2 ** (n + 1) - 1


@pytest.mark.parametrize("n", SIZES)
def test_f6_recurrence(n):
    assert ops(fr.f6, n) == w6(n)


@pytest.mark.parametrize("n", SIZES)
def test_f7_fixed_n_log_n(n):
    assert ops(fr.f7_fixed, n) == n * n.bit_length()


@pytest.mark.parametrize("n", range(0, 20))
def test_f8_fixed_fibonacci_calls(n):
    assert ops(fr.f8_fixed, n) == 2 * fib(n + 1) - 1


@pytest.mark.parametrize("n", SIZES)
def test_f9_quadratic(n):
    assert ops(fr.f9, n) == n + n * n


def test_f7_original_never_terminates():
    with pytest.raises(OpLimitExceeded):
        run(fr.f7, 1, limit=10_000)


@pytest.mark.parametrize("n", [0, 2, 3, 10])
def test_f8_original_fails_for_every_n_except_one(n):
    with pytest.raises((OpLimitExceeded, RecursionError)):
        run(fr.f8, n, limit=10_000)


def test_f8_original_only_works_for_one():
    assert run(fr.f8, 1)[1] == 1


def test_f5_original_negative_input_never_terminates():
    with pytest.raises((OpLimitExceeded, RecursionError)):
        run(fr.f5, -1, limit=10_000)


def test_f5_fixed_handles_negative_input():
    assert run(fr.f5_fixed, -1)[1] == 1