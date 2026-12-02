import random

from case_2_resource_allocation.dual_node_packing import (
    combined_upper_bound,
    exhaustive_three_way,
    random_dual_instance,
    run_dual_experiment,
    sequential_greedy,
)


def show_comparison_table():
    print("Comparison on random instances (n = 12):")
    print(f"{'#':>3} {'W1':>4} {'W2':>4} {'seq':>6} {'3^n opt':>8} {'bound':>8} {'seq gap%':>9} {'bound slack%':>13}")
    rng = random.Random(7)
    for number in range(1, 9):
        items, w1, w2 = random_dual_instance(rng, 12)
        sequential = sequential_greedy(items, w1, w2)[0]
        best, _, visited = exhaustive_three_way(items, w1, w2)
        bound = combined_upper_bound(items, w1, w2)
        seq_gap = 100.0 * (best - sequential) / best
        slack = 100.0 * (bound - best) / bound
        print(f"{number:>3} {w1:>4} {w2:>4} {sequential:>6} {best:>8} {bound:>8.1f} {seq_gap:>9.2f} {slack:>13.2f}")
    print(f"  full assignment space = 3^12 = {3 ** 12}; branches visited after pruning on the last instance = {visited}")


def show_failing_instance():
    items = [(4, 40), (10, 80), (7, 70), (10, 90)]
    w1, w2 = 10, 15
    sequential, first, second, _ = sequential_greedy(items, w1, w2)
    best, assignment, _ = exhaustive_three_way(items, w1, w2)
    bound = combined_upper_bound(items, w1, w2)
    names = {0: "Node 1", 1: "Node 2", 2: "queued"}
    print(f"\nFailing instance: items (weight, value) = {items}, W1 = {w1}, W2 = {w2}")
    print(f"  sequential greedy: Node 1 = {first}, Node 2 = {second}, value = {sequential}")
    print(f"  3^n optimum      : {[names[node] for node in assignment]}, value = {best}")
    print(f"  upper bound (W1+W2 = {w1 + w2}) : {bound:g}")
    print(f"  sequential loses {best - sequential} ({100.0 * (best - sequential) / best:.1f}%)")


def show_tightness():
    report = run_dual_experiment(100, 12, 2026)
    print(f"\nTightness analysis over {report['instances']} instances, n = 12:")
    print(f"  sequential finds the optimum   : {report['sequential_optimal_percent']:.1f}%")
    print(f"  average sequential gap         : {report['average_sequential_gap']:.2f}%")
    print(f"  maximum sequential gap         : {report['max_sequential_gap']:.2f}%")
    print(f"  bound equals the optimum       : {report['bound_tight_percent']:.1f}%")
    print(f"  average bound slack            : {report['average_bound_slack']:.2f}%")
    print(f"  maximum bound slack            : {report['max_bound_slack']:.2f}%")


def main():
    show_comparison_table()
    show_failing_instance()
    show_tightness()


if __name__ == "__main__":
    main()