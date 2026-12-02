from common.harness import Counter
from case_1_queue_pipeline.sorting import merge, merge_sort


def strategy_a(master, batch, c):
    return merge_sort(master + batch, c)


def strategy_b(master, batch, c):
    return merge(master, batch, c)


def insertion_position(a, x, c):
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        c.tick()
        if a[mid] >= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def strategy_c(master, batch, c, moves=None):
    out = list(master)
    for x in batch:
        position = insertion_position(out, x, c)
        if moves is not None:
            moves.tick(len(out) - position)
        out.insert(position, x)
    return out


def strategy_c_stats(master, batch):
    comparisons = Counter()
    moves = Counter()
    result = strategy_c(master, batch, comparisons, moves)
    return result, comparisons.ops, moves.ops