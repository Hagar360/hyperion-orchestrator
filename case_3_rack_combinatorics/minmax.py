def minmax_scans(a, c):
    low = a[0]
    for i in range(1, len(a)):
        c.tick()
        if a[i] < low:
            low = a[i]
    high = a[0]
    for i in range(1, len(a)):
        c.tick()
        if a[i] > high:
            high = a[i]
    return low, high


def minmax_dc(a, c, lo=0, hi=None):
    if hi is None:
        hi = len(a) - 1
    if lo == hi:
        return a[lo], a[lo]
    mid = (lo + hi) // 2
    left_min, left_max = minmax_dc(a, c, lo, mid)
    right_min, right_max = minmax_dc(a, c, mid + 1, hi)
    c.tick()
    low = left_min if left_min < right_min else right_min
    c.tick()
    high = left_max if left_max > right_max else right_max
    return low, high


def minmax_dc_pairs(a, c, lo=0, hi=None):
    if hi is None:
        hi = len(a) - 1
    if lo == hi:
        return a[lo], a[lo]
    if hi == lo + 1:
        c.tick()
        if a[lo] < a[hi]:
            return a[lo], a[hi]
        return a[hi], a[lo]
    mid = (lo + hi) // 2
    left_min, left_max = minmax_dc_pairs(a, c, lo, mid)
    right_min, right_max = minmax_dc_pairs(a, c, mid + 1, hi)
    c.tick()
    low = left_min if left_min < right_min else right_min
    c.tick()
    high = left_max if left_max > right_max else right_max
    return low, high