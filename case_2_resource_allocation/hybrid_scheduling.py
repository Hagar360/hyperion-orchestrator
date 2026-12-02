from functools import cmp_to_key


def subset_tables(jobs):
    size = 1 << len(jobs)
    weights = [0] * size
    values = [0] * size
    for mask in range(1, size):
        low = mask & -mask
        index = low.bit_length() - 1
        rest = mask ^ low
        weights[mask] = weights[rest] + jobs[index][0]
        values[mask] = values[rest] + jobs[index][1]
    return weights, values


def sort_by_ratio(tasks):
    comparisons = 0

    def compare(a, b):
        nonlocal comparisons
        comparisons += 1
        left = a[1] * b[0]
        right = b[1] * a[0]
        return (right > left) - (left > right)

    ordered = sorted(tasks, key=cmp_to_key(compare))
    return ordered, comparisons


def naive_fill(tasks, remaining):
    ordered, ops = sort_by_ratio(tasks)
    value = 0.0
    for weight, gain in ordered:
        if remaining <= 0:
            break
        ops += 1
        if weight <= remaining:
            value += gain
            remaining -= weight
        else:
            value += gain * remaining / weight
            remaining = 0
    return value, ops


def prepare_tasks(tasks):
    ordered, ops = sort_by_ratio(tasks)
    prefix_weight = [0]
    prefix_value = [0]
    for weight, gain in ordered:
        prefix_weight.append(prefix_weight[-1] + weight)
        prefix_value.append(prefix_value[-1] + gain)
    return ordered, prefix_weight, prefix_value, ops


def fast_fill(ordered, prefix_weight, prefix_value, remaining):
    low, high = 0, len(ordered)
    probes = 0
    while low < high:
        mid = (low + high + 1) // 2
        probes += 1
        if prefix_weight[mid] <= remaining:
            low = mid
        else:
            high = mid - 1
    value = prefix_value[low]
    if low < len(ordered):
        weight, gain = ordered[low]
        value += gain * (remaining - prefix_weight[low]) / weight
    return value, probes


def hybrid_naive(jobs, tasks, capacity):
    weights, values = subset_tables(jobs)
    best, best_mask, ops = -1.0, 0, 0
    for mask in range(len(weights)):
        if weights[mask] > capacity:
            continue
        ops += 1
        gain, used = naive_fill(tasks, capacity - weights[mask])
        ops += used
        total = values[mask] + gain
        if total > best:
            best, best_mask = total, mask
    return best, best_mask, ops


def hybrid_optimized(jobs, tasks, capacity):
    weights, values = subset_tables(jobs)
    ordered, prefix_weight, prefix_value, ops = prepare_tasks(tasks)
    best, best_mask = -1.0, 0
    for mask in range(len(weights)):
        if weights[mask] > capacity:
            continue
        ops += 1
        gain, probes = fast_fill(ordered, prefix_weight, prefix_value, capacity - weights[mask])
        ops += probes
        total = values[mask] + gain
        if total > best:
            best, best_mask = total, mask
    return best, best_mask, ops