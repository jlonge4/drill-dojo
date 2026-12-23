"""
11 - SLIDING WINDOW

For questions about a CONTIGUOUS chunk of a list or string.

  Fixed size: slide along by adding the new item and dropping the old one,
  instead of re-adding the whole window each time.

  Variable size:
        left = 0
        for right in range(len(items)):
            add items[right] to the window
            while the window is invalid:
                remove items[left]
                left += 1
            the window is valid here, update your best

It looks like nested loops, but left only ever moves forward, so it's O(n).
"""
from checker import check, summary, t


def max_window_sum(nums, k):
    """Largest sum of any k numbers in a row. Assume 1 <= k <= len(nums).

    [2, 1, 5, 1, 3], 3 -> 9
    """
    # YOUR CODE HERE
    pass


def best_profit(prices):
    """Buy on one day, sell on a later day. Return the most profit, or 0.

    [7, 1, 5, 3, 6, 4] -> 5
    """
    # YOUR CODE HERE
    pass


def longest_unique_substring(s):
    """Length of the longest stretch with no repeated characters.

    "abcabcbb" -> 3
    """
    # YOUR CODE HERE
    pass


def shortest_subarray(nums, target):
    """Length of the shortest contiguous chunk with sum >= target, or 0 if
    there isn't one. All numbers are positive.

    [2, 3, 1, 2, 4, 3], 7 -> 2      (4 + 3)

    Hint: here you shrink while the window IS valid.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(max_window_sum, t([2, 1, 5, 1, 3], 3, out=9), t([-1, -2], 1, out=-1), t([4, 2], 2, out=6))
    check(best_profit, t([7, 1, 5, 3, 6, 4], out=5), t([5, 4, 3], out=0), t([], out=0))
    check(longest_unique_substring, t("abcabcbb", out=3), t("bbb", out=1), t("", out=0), t("abba", out=2))
    check(shortest_subarray, t([2, 3, 1, 2, 4, 3], 7, out=2), t([1, 1], 5, out=0), t([9], 5, out=1))
    summary()
