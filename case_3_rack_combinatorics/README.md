# Case 3: Rack Topology & Pipeline Combinatorics

Four tasks on recursion, induction and divide and conquer.
Every algorithm counts its basic operations through the shared harness in `common/harness.py`.

## Files

| File | Task | Purpose |
|---|---|---|
| `hanoi.py` | 3.1 | Blade migration, move counts, transfer time |
| `wear.py` | 3.2 | Backplane wear cost, closed form, verification table |
| `fibonacci.py` | 3.3 | Naive recursion, iterative DP, call-count formula, tree as text |
| `benchmark_fibonacci.py` | 3.3 | Naive vs DP benchmark for n = 10, 20, 30, 40 |
| `draw_tree.py` | 3.3 | Recursion tree diagram |
| `minmax.py` | 3.4 | Two scans vs divide and conquer |

## Task 3.1: Blade Server Migration

Base case: `n = 0` (nothing to move).
Move n-1 blades to the spare rack, move blade n, move the n-1 blades onto it.

Recurrence: M(n) = 2M(n-1) + 1 with M(0) = 0.
Backward substitution: M(n) = 2^k M(n-k) + 2^k - 1, and k = n gives **M(n) = 2^n - 1**.

| n | Moves | Time at 45 s per move |
|---|---|---|
| 5 | 31 | 1,395 s (23.25 min) |
| 10 | 1,023 | 46,035 s (12.8 h) |
| 20 | 1,048,575 | 47,185,875 s (about 546 days) |

The Master Theorem needs T(n) = aT(n/b) + f(n). Here the problem shrinks by subtraction (n-1), not by division, so no b exists and the theorem does not apply.

Recommendation: keep a migration at 6 blades or fewer (63 moves, about 47 minutes). 7 blades takes about 1.6 hours and each extra blade doubles the time and the wear.

## Task 3.2: Wear Analysis

Blade i moves exactly 2^(n-i) times, and the sum over all blades is 2^n - 1.
With a cost of i credits per move:

C(n) = sum of i * 2^(n-i) for i = 1..n = 2^n * (2 - (n+2)/2^n) = **2^(n+1) - n - 2**

Second proof: C(n) = 2C(n-1) + n (move n-1 blades twice, blade n once at cost n).

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| C(n) | 1 | 4 | 11 | 26 | 57 | 120 | 247 | 502 | 1013 | 2036 |

The simulated cost, the summation and the closed form agree for n = 1..10 (`results/case3_wear_verification.csv`).
For n >= 2, Blade 1 and Blade 2 tie for the highest cumulative wear (2^(n-1) credits each). For n = 1 only Blade 1 exists.

## Task 3.3: Pipeline Stage Transitions

R(n) = R(n-1) + R(n-2), R(1) = 1, R(2) = 2.
Naive call count: T(n) = T(n-1) + T(n-2) + 1 with T(1) = T(2) = 1, which solves to **T(n) = 2 Fib(n) - 1**.

The tree for n = 6 has 15 calls but only 6 distinct subproblems (`results/case3_recursion_tree_n6.png`).
R(2) is computed 5 times, R(1) and R(3) 3 times each, R(4) twice.

Bounds: T(n) <= 2^n for every n >= 1. The lower bound 2^(n/2) <= T(n) holds from n >= 3 (it fails at n = 1 and 2), so the induction starts from the base cases n = 3 and n = 4.

| n | Naive calls | DP operations |
|---|---|---|
| 10 | 109 | 9 |
| 20 | 13,529 | 19 |
| 30 | 1,664,079 | 29 |
| 40 | 204,668,309 | 39 |

Timings are in `results/case3_fibonacci_benchmark.csv` and the plot is `results/case3_fibonacci_benchmark.png`.
The DP version is Theta(n) because it computes each subproblem once.

## Task 3.4: Min and Max

Method A (two scans): 2(n-1) comparisons.
Method B (divide and conquer, 2 comparisons to combine): C(n) = 2C(n/2) + 2, C(1) = 0.
Master Theorem: a = 2, b = 2, f(n) = 2 = O(n^(log_2 2 - e)), case 1, so Theta(n).
Backward substitution gives C(n) = 2n - 2 for n = 2^k.

Pairwise base case (one comparison for two elements, C(2) = 1): C(n) = 3n/2 - 2.

| n | Two scans | D&C, 2 comparisons | D&C, pairwise base |
|---|---|---|---|
| 8 | 14 | 14 | 10 |
| 16 | 30 | 30 | 22 |
| 1024 | 2046 | 2046 | 1534 |

Divide and conquer as specified does not change the order of growth (Theta(n)) and uses exactly as many comparisons as two scans.
Only the pairwise base case reduces the leading constant, from 2 to 1.5.
The comparison count does not depend on the input order.

## Run

````
pytest -q
python -m case_3_rack_combinatorics.wear
python -m case_3_rack_combinatorics.benchmark_fibonacci
python -m case_3_rack_combinatorics.draw_tree
````