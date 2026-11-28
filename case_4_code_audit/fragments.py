def f1(n, c):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            c.tick()


def f2(n, c):
    i = n
    while i >= 1:
        for j in range(1, i + 1):
            c.tick()
        i = i // 2


def f3(n, c):
    i = 1
    while i <= n:
        for j in range(1, n + 1):
            c.tick()
        i = i * 2


def f4(n, c):
    if n <= 1:
        return 1
    for i in range(1, n + 1):
        c.tick()
    return f4(n // 2, c) + f4(n // 2, c)


def f5(n, c):
    c.tick()
    if n == 0:
        return 0
    return f5(n - 1, c) + f5(n - 1, c)


def f5_fixed(n, c):
    c.tick()
    if n <= 0:
        return 0
    return f5_fixed(n - 1, c) + f5_fixed(n - 1, c)


def f6(n, c):
    if n <= 1:
        return 1
    for i in range(1, n * n + 1):
        c.tick()
    return f6(n // 3, c)


def f7(n, c):
    for i in range(1, n + 1):
        j = 1
        while j <= n:
            c.tick()
            j = j // 2


def f7_fixed(n, c):
    for i in range(1, n + 1):
        j = 1
        while j <= n:
            c.tick()
            j = j * 2


def f8(n, c):
    c.tick()
    if n == 1:
        return 1
    return f8(n - 1, c) + f8(n - 2, c)


def f8_fixed(n, c):
    c.tick()
    if n <= 1:
        return 1
    return f8_fixed(n - 1, c) + f8_fixed(n - 2, c)


def f9(n, c):
    for i in range(1, n + 1):
        c.tick()
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            c.tick()