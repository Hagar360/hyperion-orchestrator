from case_2_resource_allocation.fractional_knapsak import fractional_greedy

HAND_TRACE = [
    ("LLM Fine-Tune", 60, 180),
    ("Vision Transformer A", 50, 140),
    ("Vision Transformer B", 50, 140),
    ("Embedding Stream", 30, 60),
    ("Log Compression", 40, 40),
]


def show_ratios():
    print("Ratios (value / weight):")
    for name, weight, value in HAND_TRACE:
        print(f"  {name:22s} {value}/{weight} = {value / weight:.2f}")


def show_counterexample(title, items, capacity, other):
    best, _, _ = fractional_greedy(items, capacity, "ratio")
    wrong, _, _ = fractional_greedy(items, capacity, other)
    print(f"\n{title}: items (weight, value) = {items}, W = {capacity}")
    print(f"  ratio rule  -> {best:g}")
    print(f"  {other} rule -> {wrong:g}")


def show_fractional_bound():
    items = [(weight, value) for _, weight, value in HAND_TRACE]
    total, comparisons, taken = fractional_greedy(items, 100)
    print("\nFractional upper bound (all items divisible, W = 100):")
    for (weight, value), fraction in taken:
        print(f"  item ({weight}, {value}) take {fraction:.2f} -> {value * fraction:g}")
    print(f"  total = {total:g}, comparisons = {comparisons}")


def main():
    show_ratios()
    show_fractional_bound()
    show_counterexample("Value-first fails", [(10, 60), (5, 50)], 10, "value")
    show_counterexample("Lowest-weight fails", [(2, 2), (20, 200)], 10, "weight")


if __name__ == "__main__":
    main()