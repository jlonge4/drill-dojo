"""
23 - DYNAMIC PROGRAMMING

Scary name, simple idea: recursion that remembers its answers.

    def fib(n, memo=None):
        if memo is None:
            memo = {}
        if n < 2:
            return n
        if n not in memo:
            memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
        return memo[n]

Or let Python do the remembering: put @cache (from functools) above the
function. Arguments must be hashable, so an inner function taking indexes works
well.

The recipe:
  1. Write the plain recursive version: what choices do I have right now?
  2. Notice it solves the same subproblems again and again
  3. Add a memo

Some tests here are too slow without the memo. That's on purpose.
"""
from functools import cache

from checker import check, summary, t


def climb_stairs(n):
    """You can climb 1 or 2 steps at a time. How many ways are there to climb
    n stairs?

    3 -> 3      (1+1+1, 1+2, 2+1)
    """
    # YOUR CODE HERE
    pass


def max_loot(houses):
    """Pick houses to get the most money, but never two next to each other.

    [2, 7, 9, 3, 1] -> 12      (2 + 9 + 1)
    """
    # YOUR CODE HERE
    pass


def grid_paths(rows, cols):
    """Moving only right or down, how many ways are there from the top left to
    the bottom right?

    2, 3 -> 3
    """
    # YOUR CODE HERE
    pass


def fewest_coins(coins, amount):
    """Fewest coins that make the amount, or -1. Use each coin as often as
    you like.

    [1, 5, 10], 12 -> 3      (10 + 1 + 1)
    """
    # YOUR CODE HERE
    pass


def longest_common_subsequence(a, b):
    """Length of the longest sequence of letters found in both strings in the
    same order. They don't have to be side by side.

    "abcde", "ace" -> 3

    Hint: compare the first letters. If they match, use both. If not, try
    skipping one from either side.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(climb_stairs, t(3, out=3), t(1, out=1), t(5, out=8), t(60, out=2504730781961))
    check(max_loot, t([2, 7, 9, 3, 1], out=12), t([2, 1, 1, 2], out=4), t([], out=0), t([1] * 80, out=40))
    check(grid_paths, t(2, 3, out=3), t(1, 1, out=1), t(3, 3, out=6), t(18, 18, out=2333606220))
    check(fewest_coins, t([1, 5, 10], 12, out=3), t([1, 3, 4], 6, out=2), t([5], 3, out=-1), t([2], 0, out=0),
          t([1, 2, 5], 100, out=20))
    check(longest_common_subsequence, t("abcde", "ace", out=3), t("abc", "xyz", out=0),
          t("abcdefghij" * 3, "jihgfedcba" * 3, out=5))
    summary()
