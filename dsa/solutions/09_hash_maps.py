"""Solutions for 09_hash_maps.py (one good way, not the only way)."""
def two_sum(nums, target):
    # O(n) time, O(n) space
    seen = {}  # number -> index
    for i, num in enumerate(nums):
        if target - num in seen:
            return [seen[target - num], i]
        seen[num] = i


def is_anagram(a, b):
    # O(n) time. sorted(a) == sorted(b) also works, in O(n log n)
    if len(a) != len(b):
        return False
    counts = {}
    for char in a:
        counts[char] = counts.get(char, 0) + 1
    for char in b:
        if counts.get(char, 0) == 0:
            return False
        counts[char] -= 1
    return True


def first_unique_char(s):
    # O(n) time: one pass to count, one to look
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    for i, char in enumerate(s):
        if counts[char] == 1:
            return i
    return -1


def group_anagrams(words):
    # O(n * k log k) for n words of length k
    groups = {}
    for word in words:
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


def longest_streak(nums):
    # O(n): each number is visited once by the for and once by a while
    numbers = set(nums)
    best = 0
    for num in numbers:
        if num - 1 not in numbers:
            length = 1
            while num + length in numbers:
                length += 1
            best = max(best, length)
    return best
