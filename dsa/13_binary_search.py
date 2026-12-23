"""
13 - BINARY SEARCH

Cut the search space in half each step. O(log n), so a million items takes
about 20 steps.

    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        ...
        left = mid + 1      answer is to the right
        right = mid - 1     answer is to the left

Always move PAST mid, or you can loop forever. It works on more than sorted
lists: anything where the answers go no, no, no, yes, yes, yes.
"""
from checker import check, summary, t


def binary_search(nums, target):
    """nums is sorted. Return the index of target, or -1.

    [1, 3, 5, 7], 5 -> 2
    """
    # YOUR CODE HERE
    pass


def insert_position(nums, target):
    """Index of the first number >= target (where you'd insert it to stay
    sorted). If all are smaller, that's len(nums).

    [1, 3, 5], 4 -> 2      [1, 3, 5], 3 -> 1
    """
    # YOUR CODE HERE
    pass


def integer_sqrt(n):
    """Largest whole number whose square is <= n. No ** 0.5 or math.sqrt.

    10 -> 3      16 -> 4
    """
    # YOUR CODE HERE
    pass


def min_eating_speed(piles, hours):
    """Each hour you pick one pile and eat up to `speed` bananas from it. If
    the pile runs out, you wait for the next hour. Return the slowest whole
    speed that finishes every pile in time. Assume hours >= len(piles).

    [3, 6, 7, 11], 8 -> 4

    Hint: binary search the SPEED, from 1 to max(piles). A pile takes
    -(-pile // speed) hours, which is division rounded up.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(binary_search, t([1, 3, 5, 7], 5, out=2), t([1, 3], 2, out=-1), t([], 1, out=-1), t([4], 4, out=0))
    check(insert_position, t([1, 3, 5], 4, out=2), t([1, 3, 5], 3, out=1), t([1], 9, out=1), t([], 1, out=0),
          t([2, 2, 2], 2, out=0))
    check(integer_sqrt, t(10, out=3), t(16, out=4), t(0, out=0), t(1, out=1), t(10**12, out=10**6))
    check(min_eating_speed, t([3, 6, 7, 11], 8, out=4), t([30, 11, 23, 4, 20], 5, out=30), t([5], 5, out=1))
    summary()
