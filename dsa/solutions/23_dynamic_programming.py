"""Solutions for 23_dynamic_programming.py (one good way, not the only way)."""
from functools import cache


def climb_stairs(n):
    @cache
    def ways(left):
        if left <= 1:
            return 1
        return ways(left - 1) + ways(left - 2)

    return ways(n)


def max_loot(houses):
    @cache
    def best(i):
        if i >= len(houses):
            return 0
        take = houses[i] + best(i + 2)
        skip = best(i + 1)
        return max(take, skip)

    return best(0)


def grid_paths(rows, cols):
    @cache
    def paths(r, c):
        if r == 1 or c == 1:
            return 1
        return paths(r - 1, c) + paths(r, c - 1)

    return paths(rows, cols)


def fewest_coins(coins, amount):
    # bottom-up version: solve 0, then 1, then 2, ... up to amount
    fewest = [0] + [float("inf")] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                fewest[total] = min(fewest[total], fewest[total - coin] + 1)
    return -1 if fewest[amount] == float("inf") else fewest[amount]


def longest_common_subsequence(a, b):
    @cache
    def longest(i, j):
        if i == len(a) or j == len(b):
            return 0
        if a[i] == b[j]:
            return 1 + longest(i + 1, j + 1)
        return max(longest(i + 1, j), longest(i, j + 1))

    return longest(0, 0)
