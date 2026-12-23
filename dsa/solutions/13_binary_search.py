"""Solutions for 13_binary_search.py (one good way, not the only way)."""
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def insert_position(nums, target):
    # the standard library version is bisect.bisect_left
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] >= target:
            right = mid - 1  # might be the answer, but look for an earlier one
        else:
            left = mid + 1
    return left


def integer_sqrt(n):
    left, right = 0, n
    while left <= right:
        mid = (left + right) // 2
        if mid * mid <= n:
            left = mid + 1
        else:
            right = mid - 1
    return right


def min_eating_speed(piles, hours):
    left, right = 1, max(piles)
    while left <= right:
        speed = (left + right) // 2
        needed = sum(-(-pile // speed) for pile in piles)
        if needed <= hours:
            right = speed - 1  # fast enough, try slower
        else:
            left = speed + 1
    return left
