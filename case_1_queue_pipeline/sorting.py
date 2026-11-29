def insertion_sort(a, c):
    a = list(a)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            c.tick()
            if a[j] < key:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = key
    return a


def selection_sort(a, c):
    a = list(a)
    n = len(a)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            c.tick()
            if a[j] > a[best]:
                best = j
        a[i], a[best] = a[best], a[i]
    return a


def merge(left, right, c):
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        c.tick()
        if left[i] >= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def merge_sort(a, c):
    if len(a) <= 1:
        return list(a)
    mid = len(a) // 2
    left = merge_sort(a[:mid], c)
    right = merge_sort(a[mid:], c)
    return merge(left, right, c)


def median_of_three(a, lo, mid, hi, c):
    c.tick()
    lo_lt_mid = a[lo] < a[mid]
    c.tick()
    mid_lt_hi = a[mid] < a[hi]
    if lo_lt_mid == mid_lt_hi:
        return mid
    c.tick()
    lo_lt_hi = a[lo] < a[hi]
    if lo_lt_mid:
        return hi if lo_lt_hi else lo
    return lo if lo_lt_hi else hi


def choose_pivot(a, lo, hi, c):
    if hi - lo < 2:
        return lo
    return median_of_three(a, lo, (lo + hi) // 2, hi, c)


def partition(a, lo, hi, c):
    p = choose_pivot(a, lo, hi, c)
    a[p], a[hi] = a[hi], a[p]
    pivot = a[hi]
    i = lo
    for j in range(lo, hi):
        c.tick()
        if a[j] > pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[hi] = a[hi], a[i]
    return i


def quick_sort(a, c):
    a = list(a)

    def sort(lo, hi):
        while lo < hi:
            p = partition(a, lo, hi, c)
            if p - lo < hi - p:
                sort(lo, p - 1)
                lo = p + 1
            else:
                sort(p + 1, hi)
                hi = p - 1

    sort(0, len(a) - 1)
    return a