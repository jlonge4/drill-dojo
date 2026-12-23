"""
09 - HASH MAP PATTERNS

The big idea: remember what you've seen so you never have to look back.
That often turns an O(n^2) double loop into one O(n) pass.

    for each item:
        have I already seen the thing that would complete this one?
        if not, store this one for later

Worked example, first repeated number:

    seen = set()
    for n in nums:
        if n in seen:
            return n
        seen.add(n)
"""
from checker import check, summary, t


def two_sum(nums, target):
    """Return the indexes [i, j] (i < j) of the two numbers that add to target.
    There is always exactly one answer.

    [2, 7, 11, 15], 9 -> [0, 1]
    """
    # YOUR CODE HERE
    pass


def is_anagram(a, b):
    """True if a and b use exactly the same letters.

    "listen", "silent" -> True
    """
    # YOUR CODE HERE
    pass


def first_unique_char(s):
    """Return the index of the first character that never repeats, or -1.

    "aabcb" -> 3
    """
    # YOUR CODE HERE
    pass


def group_anagrams(words):
    """Group words that are anagrams of each other, in any order.

    ["eat", "tea", "bat"] -> [["eat", "tea"], ["bat"]]

    Hint: what could you use as a key that all anagrams share?
    """
    # YOUR CODE HERE
    pass


def longest_streak(nums):
    """Length of the longest run of consecutive numbers, in any order.

    [100, 4, 200, 1, 3, 2] -> 4      (1, 2, 3, 4)

    Hint: put them in a set. Only start counting at a number with no n-1.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(two_sum, t([2, 7, 11, 15], 9, out=[0, 1]), t([3, 2, 4], 6, out=[1, 2]), t([3, 3], 6, out=[0, 1]))
    check(is_anagram, t("listen", "silent", out=True), t("aab", "abb", out=False), t("a", "ab", out=False))
    check(first_unique_char, t("aabcb", out=3), t("aabb", out=-1), t("", out=-1))
    check(group_anagrams, t(["eat", "tea", "bat"], out=[["eat", "tea"], ["bat"]]), t([], out=[]), any_order="deep")
    check(longest_streak, t([100, 4, 200, 1, 3, 2], out=4), t([], out=0), t([1, 1, 2], out=2))
    summary()
