import random
from functools import cmp_to_key


def fractional_bound(items, capacity):
    ordered = sorted(items, key=lambda item: item[1] / item[0], reverse=True)
    remaining = capacity
    total = 0.0
    for weight, value in ordered:
        if remaining <= 0:
            break
        if weight <= remaining:
            total += value
            remaining -= weight
        else:
            total += value * remaining / weight
            remaining = 0
    return total


def greedy_01(items, capacity):
    comparisons = 0

    def compare(a, b):
        nonlocal comparisons
        comparisons += 1
        left = a[1] * b[0]
        right = b[1] * a[0]
        return (right > left) - (left > right)

    ordered = sorted(items, key=cmp_to_key(compare))
    remaining = capacity
    total = 0
    for weight, value in ordered:
        comparisons += 1
        if weight <= remaining:
            total += value
            remaining -= weight
    return total, comparisons


def exhaustive_01(items, capacity):
    n = len(items)
    size = 1 << n
    weights = [0] * size
    values = [0] * size
    best = 0
    checked = 0
    for mask in range(1, size):
        low = mask & -mask
        index = low.bit_length() - 1
        rest = mask ^ low
        weights[mask] = weights[rest] + items[index][0]
        values[mask] = values[rest] + items[index][1]
        checked += 1
        if weights[mask] <= capacity and values[mask] > best:
            best = values[mask]
    return best, checked


def dp_01(items, capacity):
    table = [0] * (capacity + 1)
    cells = 0
    for weight, value in items:
        for w in range(capacity, weight - 1, -1):
            cells += 1
            candidate = table[w - weight] + value
            if candidate > table[w]:
                table[w] = candidate
    return table[capacity], cells


def random_instance(rng, n):
    items = [(rng.randint(5, 40), rng.randint(10, 100)) for _ in range(n)]
    total_weight = sum(weight for weight, _ in items)
    capacity = rng.randint(int(total_weight * 0.3), int(total_weight * 0.6))
    return items, capacity


def run_experiment(instances=100, n=12, seed=2026):
    rng = random.Random(seed)
    optimal_hits = 0
    gaps = []
    for _ in range(instances):
        items, capacity = random_instance(rng, n)
        best, _ = exhaustive_01(items, capacity)
        greedy, _ = greedy_01(items, capacity)
        gap = 100.0 * (best - greedy) / best if best else 0.0
        gaps.append(gap)
        if greedy == best:
            optimal_hits += 1
    return {
        "instances": instances,
        "optimal_percent": 100.0 * optimal_hits / instances,
        "average_gap": sum(gaps) / instances,
        "max_gap": max(gaps),
    }