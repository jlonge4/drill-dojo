"""Solutions for 07_generators.py (one good way, not the only way)."""
from itertools import islice


def countdown(n):
    while n > 0:
        yield n
        n -= 1


def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def running_total(nums):
    total = 0
    for num in nums:
        total += num
        yield total


def take_while_positive(nums):
    for num in nums:
        if num <= 0:
            return
        yield num


def flatten_deep(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten_deep(item)
        else:
            yield item
