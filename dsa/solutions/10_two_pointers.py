"""Solutions for 10_two_pointers.py (one good way, not the only way)."""
def reverse_list(items):
    left, right = 0, len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1
    return items


def pair_with_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return True
        if total < target:
            left += 1   # need bigger
        else:
            right -= 1  # need smaller
    return False


def move_zeros(nums):
    slow = 0  # where the next non-zero goes
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
    return nums


def merge_sorted(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    return result + a[i:] + b[j:]  # one of these is empty


def most_water(heights):
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        best = max(best, (right - left) * min(heights[left], heights[right]))
        # moving the taller wall can never help: width shrinks and the
        # shorter wall still limits the height
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best
