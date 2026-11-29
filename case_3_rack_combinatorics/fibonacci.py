def stages_naive(n, c):
    c.tick()
    if n <= 2:
        return n
    return stages_naive(n - 1, c) + stages_naive(n - 2, c)


def stages_dp(n, c):
    c.tick()
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        c.tick()
        a, b = b, a + b
    return b


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def predicted_naive_calls(n):
    return 2 * fib(n) - 1


def call_tree_lines(n, depth=0, lines=None):
    if lines is None:
        lines = []
    lines.append("    " * depth + f"R({n})")
    if n > 2:
        call_tree_lines(n - 1, depth + 1, lines)
        call_tree_lines(n - 2, depth + 1, lines)
    return lines