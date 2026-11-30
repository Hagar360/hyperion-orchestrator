import math
import random

from common.harness import Counter, OpLimitExceeded
from case_1_queue_pipeline.sorting import insertion_sort, merge_sort


def adaptive_sort(a, c):
    n = len(a)
    if n <= 1:
        return list(a)
    budget = n * math.ceil(math.log2(n))
    trial = Counter(budget)
    try:
        result = insertion_sort(a, trial)
    except OpLimitExceeded:
        c.tick(trial.ops)
        return merge_sort(a, c)
    c.tick(trial.ops)
    return result


def nearly_sorted(n, k, seed=0):
    rng = random.Random(seed)
    a = list(range(n, 0, -1))
    moved = rng.sample(a, k)
    moved_set = set(moved)
    rest = [x for x in a if x not in moved_set]
    for x in moved:
        rest.insert(rng.randint(0, len(rest)), x)
    return rest