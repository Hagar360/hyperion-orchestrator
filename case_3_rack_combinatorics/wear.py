import csv
from pathlib import Path

from common.harness import run
from case_3_rack_combinatorics.hanoi import hanoi

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"


def blade_moves(i, n):
    return 2 ** (n - i)


def blade_cost(i, n):
    return i * blade_moves(i, n)


def total_cost_sum(n):
    return sum(blade_cost(i, n) for i in range(1, n + 1))


def total_cost_closed_form(n):
    return 2 ** (n + 1) - n - 2


def cost_from_simulation(n):
    moves = []
    run(hanoi, n, "A", "C", "B", moves)
    return sum(blade for blade, _, _ in moves)


def costliest_blades(n):
    costs = {i: blade_cost(i, n) for i in range(1, n + 1)}
    top = max(costs.values())
    return [i for i, value in costs.items() if value == top]


def build_rows(max_n=10):
    rows = []
    for n in range(1, max_n + 1):
        simulated = cost_from_simulation(n)
        summed = total_cost_sum(n)
        closed = total_cost_closed_form(n)
        rows.append((n, simulated, summed, closed, simulated == summed == closed, costliest_blades(n)))
    return rows


def main():
    rows = build_rows()
    print(f"{'n':>3}{'simulated':>11}{'sum':>8}{'closed':>8}{'match':>7}  costliest blades")
    for n, simulated, summed, closed, match, top in rows:
        print(f"{n:>3}{simulated:>11}{summed:>8}{closed:>8}{str(match):>7}  {top}")
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / "case3_wear_verification.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "simulated", "sum", "closed_form", "match", "costliest_blades"])
        for n, simulated, summed, closed, match, top in rows:
            writer.writerow([n, simulated, summed, closed, match, " ".join(map(str, top))])
    print(path)


if __name__ == "__main__":
    main()