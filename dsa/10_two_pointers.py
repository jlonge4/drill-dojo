"""
10 - TWO POINTERS

Two indexes moving through a list. Common setups:

  Opposite ends, usually on SORTED data:
        left, right = 0, len(nums) - 1
        while left < right:
            ...move whichever one gets you closer to the answer

  Slow and fast: `fast` scans everything, `slow` marks where the next
  good item should go.

You get O(n) time and usually O(1) extra space.
"""
from checker import check, summary, t


def reverse_list(items):
    """Reverse the list by swapping from both ends, then return it.
    No slicing or reversed().

    [1, 2, 3] -> [3, 2, 1]
    """
    # YOUR CODE HERE
    pass


def pair_with_sum(nums, target):
    """nums is SORTED. Return True if two different positions add to target.
    Use no extra data structures.

    [1, 3, 4, 8], 11 -> True
    """
    # YOUR CODE HERE
    pass


def move_zeros(nums):
    """Move all zeros to the end, keep the order of the rest, return nums.
    Try it without building a second list.

    [0, 1, 0, 3] -> [1, 3, 0, 0]
    """
    # YOUR CODE HERE
    pass


def merge_sorted(a, b):
    """Merge two sorted lists into one sorted list, without sorting.

    [1, 4], [2, 3, 5] -> [1, 2, 3, 4, 5]
    """
    # YOUR CODE HERE
    pass


def most_water(heights):
    """Each number is a wall. Pick two walls to hold the most water:
    width between them * the shorter wall.

    [1, 8, 6, 2, 5, 4, 8, 3, 7] -> 49

    Hint: start at both ends. Which wall is the one holding you back?
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(reverse_list, t([1, 2, 3], out=[3, 2, 1]), t([1, 2], out=[2, 1]), t([], out=[]))
    check(pair_with_sum, t([1, 3, 4, 8], 11, out=True), t([1, 3, 4], 8, out=False), t([4], 8, out=False))
    check(move_zeros, t([0, 1, 0, 3], out=[1, 3, 0, 0]), t([1, 2], out=[1, 2]), t([0, 0], out=[0, 0]))
    check(merge_sorted, t([1, 4], [2, 3, 5], out=[1, 2, 3, 4, 5]), t([], [1], out=[1]), t([1], [], out=[1]))
    check(most_water, t([1, 8, 6, 2, 5, 4, 8, 3, 7], out=49), t([1, 1], out=1))
    summary()
