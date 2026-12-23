"""Solutions for 22_backtracking.py (one good way, not the only way)."""
def subsets(items):
    results = []
    path = []

    def explore(i):
        if i == len(items):
            results.append(path[:])
            return
        path.append(items[i])  # take it
        explore(i + 1)
        path.pop()             # leave it
        explore(i + 1)

    explore(0)
    return results


def permutations(items):
    results = []
    path = []

    def explore():
        if len(path) == len(items):
            results.append(path[:])
            return
        for item in items:
            if item not in path:
                path.append(item)
                explore()
                path.pop()

    explore()
    return results


def phone_letters(digits):
    keys = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
    if not digits:
        return []
    results = []

    def explore(i, word):
        if i == len(digits):
            results.append(word)
            return
        for letter in keys[digits[i]]:
            explore(i + 1, word + letter)  # a new string, so nothing to undo

    explore(0, "")
    return results


def combination_sum(nums, target):
    results = []
    path = []

    def explore(start, remaining):
        if remaining == 0:
            results.append(path[:])
            return
        for i in range(start, len(nums)):
            if nums[i] <= remaining:
                path.append(nums[i])
                explore(i, remaining - nums[i])  # i, not i + 1: reuse is ok
                path.pop()

    explore(0, target)
    return results
