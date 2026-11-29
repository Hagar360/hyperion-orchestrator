def f5_one_call(n, c):
    c.tick()
    if n <= 0:
        return 0
    x = f5_one_call(n - 1, c)
    return x + x


def f8_iterative(n, c):
    c.tick()
    if n <= 1:
        return 1
    a, b = 1, 1
    for _ in range(2, n + 1):
        c.tick()
        a, b = b, a + b
    return b