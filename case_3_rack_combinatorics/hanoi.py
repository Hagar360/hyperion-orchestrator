def hanoi(n, source, target, spare, moves, c):
    if n == 0:
        return
    hanoi(n - 1, source, spare, target, moves, c)
    c.tick()
    if moves is not None:
        moves.append((n, source, target))
    hanoi(n - 1, spare, target, source, moves, c)


def total_moves(n):
    return 2 ** n - 1


def transfer_seconds(n, seconds_per_move=45):
    return total_moves(n) * seconds_per_move