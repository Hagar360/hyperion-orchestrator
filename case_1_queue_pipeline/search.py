from common.harness import Counter


def make_registry(n):
    return [2 * i for i in range(n)]


def linear_search(a, target, c):
    for i in range(len(a)):
        c.tick()
        if a[i] == target:
            return i
    return -1


def binary_search_iterative(a, target, c):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        c.tick()
        if a[mid] == target:
            return mid
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def binary_search_recursive(a, target, c, lo=None, hi=None, calls=None):
    if lo is None:
        lo = 0
    if hi is None:
        hi = len(a) - 1
    if calls is not None:
        calls.tick()
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    c.tick()
    if a[mid] == target:
        return mid
    if a[mid] < target:
        return binary_search_recursive(a, target, c, mid + 1, hi, calls)
    return binary_search_recursive(a, target, c, lo, mid - 1, calls)


def recursive_stats(a, target):
    comparisons = Counter()
    calls = Counter()
    index = binary_search_recursive(a, target, comparisons, 0, len(a) - 1, calls)
    return index, comparisons.ops, calls.ops