"""
07 - GENERATORS

A function with `yield` hands back one value at a time and pauses in between.
Nothing is computed until someone asks for the next value.

    def count_up(n):
        i = 0
        while i < n:
            yield i
            i += 1

    for x in count_up(3): ...       0, 1, 2
    list(count_up(3))               [0, 1, 2]
    next(gen)                       get just one value

Why bother? You can process huge or infinite streams without holding it all in
memory. `yield from other` yields everything from another iterable.
"""
from itertools import islice

from checker import check, summary, t


def countdown(n):
    """Yield n, n-1, ... down to 1.

    3 -> 3, 2, 1
    """
    # YOUR CODE HERE
    pass


def fibonacci():
    """Yield Fibonacci numbers forever: 0, 1, 1, 2, 3, 5, ...

    An infinite loop is fine here, since each yield pauses it.
    """
    # YOUR CODE HERE
    pass


def running_total(nums):
    """Yield the sum so far after each number.

    [1, 2, 3] -> 1, 3, 6
    """
    # YOUR CODE HERE
    pass


def take_while_positive(nums):
    """Yield numbers until you hit one that is 0 or less, then stop.

    [3, 1, -1, 5] -> 3, 1

    Hint: a bare `return` ends a generator.
    """
    # YOUR CODE HERE
    pass


def flatten_deep(items):
    """Yield every value from a list nested to any depth.

    [1, [2, [3, 4]], 5] -> 1, 2, 3, 4, 5

    Hint: isinstance(item, list), recursion, and `yield from`.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(countdown, t(3, out=[3, 2, 1]), t(0, out=[]), convert=list)
    check(fibonacci, t(out=[0, 1, 1, 2, 3, 5, 8, 13]), convert=lambda gen: list(islice(gen, 8)))
    check(running_total, t([1, 2, 3], out=[1, 3, 6]), t([], out=[]), convert=list)
    check(take_while_positive, t([3, 1, -1, 5], out=[3, 1]), t([0], out=[]), convert=list)
    check(flatten_deep, t([1, [2, [3, 4]], 5], out=[1, 2, 3, 4, 5]), t([[], [[]]], out=[]), convert=list)
    summary()
