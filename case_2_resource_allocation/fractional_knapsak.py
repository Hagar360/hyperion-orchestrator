from functools import cmp_to_key


def ratio_key(item):
    weight, value = item
    return value / weight


def value_key(item):
    return item[1]


def weight_key(item):
    return -item[0]


HEURISTICS = {
    "ratio": ratio_key,
    "value": value_key,
    "weight": weight_key,
}


def fractional_greedy(items, capacity, heuristic="ratio"):
    key = HEURISTICS[heuristic]
    comparisons = 0

    def compare(a, b):
        nonlocal comparisons
        comparisons += 1
        ka, kb = key(a), key(b)
        return (kb > ka) - (kb < ka)

    ordered = sorted(items, key=cmp_to_key(compare))
    remaining = capacity
    total = 0.0
    taken = []
    for weight, value in ordered:
        if remaining <= 0:
            break
        comparisons += 1
        if weight <= remaining:
            taken.append(((weight, value), 1.0))
            total += value
            remaining -= weight
        else:
            fraction = remaining / weight
            taken.append(((weight, value), fraction))
            total += value * fraction
            remaining = 0
    return total, comparisons, taken