import time


class OpLimitExceeded(Exception):
    pass


class Counter:
    def __init__(self, limit=None):
        self.ops = 0
        self.limit = limit

    def tick(self, k=1):
        self.ops += k
        if self.limit is not None and self.ops > self.limit:
            raise OpLimitExceeded(self.ops)

    def reset(self):
        self.ops = 0


def run(fn, *args, limit=None):
    c = Counter(limit)
    start = time.perf_counter()
    result = fn(*args, c)
    elapsed = time.perf_counter() - start
    return result, c.ops, elapsed