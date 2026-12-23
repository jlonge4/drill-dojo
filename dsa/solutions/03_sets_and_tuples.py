"""Solutions for 03_sets_and_tuples.py (one good way, not the only way)."""
def has_duplicates(items):
    return len(set(items)) != len(items)


def shared_items(a, b):
    return sorted(set(a) & set(b))


def dedupe(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result  # shortcut: list(dict.fromkeys(items))


def min_and_max(nums):
    low = high = nums[0]
    for num in nums:
        if num < low:
            low = num
        if num > high:
            high = num
    return low, high


def unique_positions(moves):
    steps = {"U": (0, 1), "D": (0, -1), "R": (1, 0), "L": (-1, 0)}
    x = y = 0
    visited = {(0, 0)}
    for move in moves:
        dx, dy = steps[move]
        x, y = x + dx, y + dy
        visited.add((x, y))
    return len(visited)
