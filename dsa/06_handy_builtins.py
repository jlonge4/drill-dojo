"""
06 - HANDY BUILT-INS

    for i, item in enumerate(items):        index and item together
    for a, b in zip(list1, list2):          walk two lists in step
    any(n < 0 for n in nums)                True if at least one is
    all(n > 0 for n in nums)                True if every one is
    first, *rest = [1, 2, 3]                first=1, rest=[2, 3]

    from collections import Counter, defaultdict
    Counter("aab")                          Counter({"a": 2, "b": 1})
    Counter("aab").most_common(1)           [("a", 2)]
    groups = defaultdict(list)              missing keys start as []
    groups["x"].append(1)
"""
from collections import Counter, defaultdict

from checker import check, summary, t


def find_indexes(items, target):
    """Return every index where target appears. Use enumerate.

    ["a", "b", "a"], "a" -> [0, 2]
    """
    # YOUR CODE HERE
    pass


def dot_product(a, b):
    """Multiply matching positions and add it all up. Use zip.

    [1, 2, 3], [4, 5, 6] -> 32
    """
    # YOUR CODE HERE
    pass


def is_sorted(nums):
    """True if nums never decreases. Try all() with zip(nums, nums[1:]).

    [1, 2, 2] -> True
    """
    # YOUR CODE HERE
    pass


def transpose(grid):
    """Turn rows into columns.

    [[1, 2, 3], [4, 5, 6]] -> [[1, 4], [2, 5], [3, 6]]

    Hint: zip(*grid) passes each row to zip as its own argument.
    """
    # YOUR CODE HERE
    pass


def can_spell(word, letters):
    """True if word can be made from letters, using each letter at most once.
    Try Counter.

    "hello", "ollehx" -> True      "aa", "a" -> False
    """
    # YOUR CODE HERE
    pass


def students_by_grade(records):
    """Group (name, grade) tuples by grade. Use defaultdict.

    [("ana", "A"), ("bo", "B"), ("cy", "A")] -> {"A": ["ana", "cy"], "B": ["bo"]}
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(find_indexes, t(["a", "b", "a"], "a", out=[0, 2]), t([1], 2, out=[]))
    check(dot_product, t([1, 2, 3], [4, 5, 6], out=32), t([], [], out=0))
    check(is_sorted, t([1, 2, 2], out=True), t([2, 1], out=False), t([], out=True))
    check(transpose, t([[1, 2, 3], [4, 5, 6]], out=[[1, 4], [2, 5], [3, 6]]), t([[1]], out=[[1]]))
    check(can_spell, t("hello", "ollehx", out=True), t("aa", "a", out=False), t("", "abc", out=True))
    check(students_by_grade, t([("ana", "A"), ("bo", "B"), ("cy", "A")], out={"A": ["ana", "cy"], "B": ["bo"]}))
    summary()
