import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common.harness import run
from case_4_code_audit import fragments as fr
from case_4_code_audit import optimized as opt

SIZES = [10, 20, 30, 40]
CALL_BUDGET = 400_000_000
RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


PREDICTED_NAIVE_OPS = {
    "F5": lambda n: 2 ** (n + 1) - 1,
    "F8": lambda n: 2 * fib(n + 1) - 1,
}

VERSIONS = {
    "F5": {"naive": fr.f5_fixed, "optimized": opt.f5_one_call},
    "F8": {"naive": fr.f8_fixed, "optimized": opt.f8_iterative},
}


def measure(fn, n):
    _, ops, secs = run(fn, n)
    return ops, secs


def benchmark(full):
    rows = []
    for name, versions in VERSIONS.items():
        rate = None
        for n in SIZES:
            predicted = PREDICTED_NAIVE_OPS[name](n)
            if full or predicted <= CALL_BUDGET:
                ops, secs = measure(versions["naive"], n)
                rate = secs / ops
                source = "measured"
            else:
                ops, secs = predicted, predicted * rate
                source = "extrapolated"
            rows.append((name, n, "naive", ops, secs, source))
            ops_o, secs_o = measure(versions["optimized"], n)
            rows.append((name, n, "optimized", ops_o, secs_o, "measured"))
    return rows


def save_csv(rows):
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / "case4_benchmark.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["fragment", "n", "version", "ops", "seconds", "source"])
        writer.writerows(rows)
    return path


def save_plot(rows):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for ax, name in zip(axes, VERSIONS):
        for version in ("naive", "optimized"):
            pts = [(r[1], r[3]) for r in rows if r[0] == name and r[2] == version]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", label=version)
        ax.set_yscale("log")
        ax.set_xlabel("n")
        ax.set_ylabel("basic operations (log scale)")
        ax.set_title(name)
        ax.legend()
        ax.grid(True, which="both", alpha=0.3)
    fig.tight_layout()
    path = RESULTS_DIR / "case4_benchmark.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def print_table(rows):
    print(f"{'frag':<5}{'n':>4}  {'version':<10}{'ops':>18}{'seconds':>14}  source")
    for name, n, version, ops, secs, source in rows:
        print(f"{name:<5}{n:>4}  {version:<10}{ops:>18,}{secs:>14.6f}  {source}")


def main():
    full = "--full" in sys.argv
    rows = benchmark(full)
    print_table(rows)
    print(save_csv(rows))
    print(save_plot(rows))


if __name__ == "__main__":
    main()