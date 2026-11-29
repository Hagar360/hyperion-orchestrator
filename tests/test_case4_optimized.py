import pytest

from common.harness import run
from case_4_code_audit import fragments as fr
from case_4_code_audit import optimized as opt


@pytest.mark.parametrize("n", range(0, 18))
def test_f5_one_call_matches_original_result(n):
    assert run(opt.f5_one_call, n)[0] == run(fr.f5_fixed, n)[0] == 0


@pytest.mark.parametrize("n", range(0, 30))
def test_f5_one_call_is_linear(n):
    assert run(opt.f5_one_call, n)[1] == n + 1


@pytest.mark.parametrize("n", range(0, 25))
def test_f8_iterative_matches_original_result(n):
    assert run(opt.f8_iterative, n)[0] == run(fr.f8_fixed, n)[0]


@pytest.mark.parametrize("n", range(0, 60))
def test_f8_iterative_is_linear(n):
    assert run(opt.f8_iterative, n)[1] == max(n, 1)