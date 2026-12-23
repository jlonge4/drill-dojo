"""
14 - RECURSION

A function that calls itself on a smaller version of the problem.

    def total(nums):
        if not nums:                          1. base case: when to stop
            return 0
        return nums[0] + total(nums[1:])      2. smaller problem

The trick is to TRUST the recursive call. Assume total(nums[1:]) already works,
then ask: how do I use that to answer for nums?

This is the warmup for trees and graphs, so do them all without loops
(count_items can use a loop over the list, with recursion for nested lists).
"""
from checker import check, summary, t


def factorial(n):
    """n * (n-1) * ... * 1. factorial(0) is 1.

    4 -> 24
    """
    # YOUR CODE HERE
    pass


def reverse_string(s):
    """Reverse a string recursively.

    "abc" -> "cba"
    """
    # YOUR CODE HERE
    pass


def power(base, exponent):
    """base to the exponent, without **. exponent >= 0.

    2, 10 -> 1024

    Bonus: use power(base, exponent // 2) to make it O(log n).
    """
    # YOUR CODE HERE
    pass


def count_items(items):
    """Count the non-list values in a list nested to any depth.

    [1, [2, [3]], []] -> 3
    """
    # YOUR CODE HERE
    pass


def binary_strings(n):
    """Return every string of 0s and 1s with length n, in any order.

    2 -> ["00", "01", "10", "11"]
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(factorial, t(4, out=24), t(0, out=1), t(1, out=1))
    check(reverse_string, t("abc", out="cba"), t("", out=""))
    check(power, t(2, 10, out=1024), t(5, 0, out=1), t(3, 3, out=27))
    check(count_items, t([1, [2, [3]], []], out=3), t([], out=0), t([[[]]], out=0))
    check(binary_strings, t(2, out=["00", "01", "10", "11"]), t(1, out=["0", "1"]), t(0, out=[""]), any_order="outer")
    summary()
