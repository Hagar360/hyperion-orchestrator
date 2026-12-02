import random
from functools import cmp_to_key

from case_2_resource_allocation.zero_one_knapsack import fractional_bound


def ratio_order(items, indices):
    comparisons = 0

    def compare(i, j):
        nonlocal comparisons
        comparisons += 1
        left = items[i][1] * items[j][0]
        right = items[j][1] * items[i][0]
        return (right > left) - (left > right)

    return sorted(indices, key=cmp_to_key(compare)), comparisons


def greedy_fill(items, indices, capacity):
    order, ops = ratio_order(items, indices)
    remaining = capacity
    chosen = []
    value = 0
    for i in order:
        ops += 1
        if items[i][0] <= remaining:
            chosen.append(i)
            value += items[i][1]
            remaining -= items[i][0]
    return value, chosen, ops


def sequential_greedy(items, capacity_one, capacity_two):
    first_value, first_chosen, ops_one = greedy_fill(items, range(len(items)), capacity_one)
    taken = set(first_chosen)
    rest = [i for i in range(len(items)) if i not in taken]
    second_value, second_chosen, ops_two = greedy_fill(items, rest, capacity_two)
    return first_value + second_value, first_chosen, second_chosen, ops_one + ops_two


def exhaustive_three_way(items, capacity_one, capacity_two):
    n = len(items)
    best = 0
    best_assignment = [2] * n
    current = [2] * n
    visited = 0

    def search(index, load_one, load_two, value):
        nonlocal best, best_assignment, visited
        visited += 1
        if index == n:
            if value > best:
                best = value
                best_assignment = current[:]
            return
        weight, gain = items[index]
        current[index] = 2
        search(index + 1, load_one, load_two, value)
        if load_one + weight <= capacity_one:
            current[index] = 0
            search(index + 1, load_one + weight, load_two, value + gain)
        if load_two + weight <= capacity_two:
            current[index] = 1
            search(index + 1, load_one, load_two + weight, value + gain)
        current[index] = 2

    search(0, 0, 0, 0)
    return best, best_assignment, visited


def combined_upper_bound(items, capacity_one, capacity_two):
    return fractional_bound(items, capacity_one + capacity_two)


def random_dual_instance(rng, n):
    items = [(rng.randint(5, 40), rng.randint(10, 100)) for _ in range(n)]
    total_weight = sum(weight for weight, _ in items)
    capacity_one = rng.randint(int(total_weight * 0.15), int(total_weight * 0.3))
    capacity_two = rng.randint(int(total_weight * 0.15), int(total_weight * 0.3))
    return items, capacity_one, capacity_two


def run_dual_experiment(instances=100, n=12, seed=2026):
    rng = random.Random(seed)
    sequential_optimal = 0
    bound_tight = 0
    sequential_gaps = []
    bound_slacks = []
    for _ in range(instances):
        items, w1, w2 = random_dual_instance(rng, n)
        best, _, _ = exhaustive_three_way(items, w1, w2)
        sequential = sequential_greedy(items, w1, w2)[0]
        bound = combined_upper_bound(items, w1, w2)
        if sequential == best:
            sequential_optimal += 1
        if abs(bound - best) < 1e-9:
            bound_tight += 1
        sequential_gaps.append(100.0 * (best - sequential) / best if best else 0.0)
        bound_slacks.append(100.0 * (bound - best) / bound if bound else 0.0)
    return {
        "instances": instances,
        "sequential_optimal_percent": 100.0 * sequential_optimal / instances,
        "average_sequential_gap": sum(sequential_gaps) / instances,
        "max_sequential_gap": max(sequential_gaps),
        "bound_tight_percent": 100.0 * bound_tight / instances,
        "average_bound_slack": sum(bound_slacks) / instances,
        "max_bound_slack": max(bound_slacks),
    }