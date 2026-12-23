"""Solutions for 01_list_comprehensions.py (one good way, not the only way)."""
def double_all(nums):
    return [num * 2 for num in nums]


def only_evens(nums):
    return [num for num in nums if num % 2 == 0]


def long_words_upper(words, n):
    return [word.upper() for word in words if len(word) > n]


def clamp_negatives(nums):
    return [num if num >= 0 else 0 for num in nums]


def flatten(grid):
    # for row in grid:  for num in row:  same order, left to right
    return [num for row in grid for num in row]


def make_grid(rows, cols):
    return [[0] * cols for _ in range(rows)]
