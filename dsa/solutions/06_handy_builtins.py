"""Solutions for 06_handy_builtins.py (one good way, not the only way)."""
from collections import Counter, defaultdict


def find_indexes(items, target):
    return [i for i, item in enumerate(items) if item == target]


def dot_product(a, b):
    return sum(x * y for x, y in zip(a, b))


def is_sorted(nums):
    return all(a <= b for a, b in zip(nums, nums[1:]))


def transpose(grid):
    return [list(column) for column in zip(*grid)]


def can_spell(word, letters):
    have = Counter(letters)
    # a missing key in a Counter is 0, not a KeyError
    return all(have[char] >= need for char, need in Counter(word).items())


def students_by_grade(records):
    groups = defaultdict(list)
    for name, grade in records:
        groups[grade].append(name)
    return groups
