"""
03 - SETS AND TUPLES

A set holds unique items and checks membership in O(1). `x in some_list` is O(n).

    seen = set()          (not {}, that's an empty dict)
    seen.add(3)
    a & b   in both       a | b   in either       a - b   in a but not b

A tuple is a fixed group of values. Unlike a list, it can go in a set or be a
dict key (as long as its contents can too), which is handy for coordinates.

    point = (2, 3)
    row, col = point      unpacking
    a, b = b, a           swap without a temp variable
"""
from checker import check, summary, t


def has_duplicates(items):
    """Return True if anything appears more than once.

    [1, 2, 1] -> True
    """
    # YOUR CODE HERE
    pass


def shared_items(a, b):
    """Return a sorted list of the unique items in both lists.

    [1, 2, 2, 3], [2, 3, 4] -> [2, 3]
    """
    # YOUR CODE HERE
    pass


def dedupe(items):
    """Remove duplicates but KEEP the original order.

    [3, 1, 3, 2, 1] -> [3, 1, 2]
    """
    # YOUR CODE HERE
    pass


def min_and_max(nums):
    """Return a tuple (smallest, largest) in one pass, without min() or max().

    [3, 1, 2] -> (1, 3)
    """
    # YOUR CODE HERE
    pass


def unique_positions(moves):
    """A robot starts at (0, 0). Count the distinct spots it stands on,
    including the start. Moves: U is y+1, D is y-1, R is x+1, L is x-1.

    "UD" -> 2      "RRL" -> 3
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(has_duplicates, t([1, 2, 1], out=True), t([1, 2], out=False), t([], out=False))
    check(shared_items, t([1, 2, 2, 3], [2, 3, 4], out=[2, 3]), t([1], [2], out=[]))
    check(dedupe, t([3, 1, 3, 2, 1], out=[3, 1, 2]), t([], out=[]))
    check(min_and_max, t([3, 1, 2], out=(1, 3)), t([-5], out=(-5, -5)), t([-3, -9], out=(-9, -3)))
    check(unique_positions, t("UD", out=2), t("RRL", out=3), t("", out=1), t("URDL", out=4))
    summary()
