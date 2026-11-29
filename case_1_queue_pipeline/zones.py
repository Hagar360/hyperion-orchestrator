from common.harness import Counter
from case_1_queue_pipeline.sorting import merge, merge_sort


def two_zone_sort(a, c):
    mid = len(a) // 2
    zone_a = Counter()
    zone_b = Counter()
    left = merge_sort(a[:mid], zone_a)
    right = merge_sort(a[mid:], zone_b)
    final = Counter()
    merged = merge(left, right, final)
    c.tick(zone_a.ops + zone_b.ops + final.ops)
    critical_path = max(zone_a.ops, zone_b.ops) + final.ops
    return merged, critical_path