import hashlib
import random

from case_1_queue_pipeline.sorting import merge_sort


def has_duplicate_brute_force(a, c):
    n = len(a)
    for i in range(n - 1):
        for j in range(i + 1, n):
            c.tick()
            if a[i] == a[j]:
                return True
    return False


def has_duplicate_sort_scan(a, c):
    ordered = merge_sort(a, c)
    for i in range(1, len(ordered)):
        c.tick()
        if ordered[i] == ordered[i - 1]:
            return True
    return False


def make_digests(n, with_duplicate=False, seed=0):
    digests = [hashlib.sha256(f"checkpoint-{i}".encode()).hexdigest() for i in range(n)]
    rng = random.Random(seed)
    rng.shuffle(digests)
    if with_duplicate and n >= 2:
        digests[rng.randrange(n - 1)] = digests[-1]
    return digests