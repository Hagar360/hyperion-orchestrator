# Case 4: Kernel Scheduler Code Audit

Nine code fragments (F1-F9) are analyzed, audited for defects, and the slowest ones are optimized.
Every fragment counts its basic operations through the shared harness in `common/harness.py`.

## Files

| File | Purpose |
|---|---|
| `fragments.py` | F1-F9 as given, plus fixed versions of F5, F7 and F8 |
| `optimized.py` | Optimized F5 (`f5_one_call`) and F8 (`f8_iterative`) |
| `benchmark.py` | Naive vs optimized comparison, writes CSV and plot to `results/` |

## Task 4.1: Complexity

| Fragment | Exact operations | Complexity |
|---|---|---|
| F1 | n(n+1)/2 | Θ(n²) |
| F2 | 2n - popcount(n) | Θ(n) |
| F3 | n(⌊log₂ n⌋ + 1) | Θ(n log n) |
| F4 | T(n) = 2T(n/2) + n | Θ(n log n) |
| F5 | 2^(n+1) - 1 calls | Θ(2ⁿ) |
| F6 | T(n) = T(n/3) + n² | Θ(n²) |
| F7 (fixed) | n(⌊log₂ n⌋ + 1) | Θ(n log n) |
| F8 (fixed) | 2·Fib(n+1) - 1 calls | Θ(φⁿ) |
| F9 | n + n² | Θ(n²) |

F5 and F8 reduce n by subtraction, so the Master Theorem does not apply to them.

## Task 4.2: Defects

| Fragment | Bug | Minimal failing input | Fix |
|---|---|---|---|
| F7 | `j = j / 2` never exceeds n, infinite loop | n = 1 | `j = j * 2` |
| F8 | base case only for n == 1, recursion reaches k(0) | n = 0 and every n >= 2 | `if (n <= 1) return 1;` |
| F5 | no stop for negative n | n = -1 | `if (n <= 0) return 0;` |

## Task 4.3: Optimization

| Fragment | Before | After | Technique |
|---|---|---|---|
| F5 | Θ(2ⁿ) | Θ(n) | one recursive call instead of two |
| F8 | Θ(φⁿ) | Θ(n) | iterative loop with two variables |

Results are in `results/case4_benchmark.csv` and `results/case4_benchmark.png`.
F5 timings for n = 30 and n = 40 are extrapolated from the measured per-call cost, because running them would take hours.

## Run

```
pytest -q
python -m case_4_code_audit.benchmark
```