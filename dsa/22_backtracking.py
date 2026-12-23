"""
22 - BACKTRACKING

Try a choice, explore it, undo it, try the next one. It's DFS over decisions.

    def explore(path):
        if path is complete:
            results.append(path[:])      copy it! path keeps changing
            return
        for choice in choices:
            path.append(choice)          choose
            explore(path)                explore
            path.pop()                   un-choose

Forgetting the copy is the classic bug: you end up with a list of empty lists.
All of these can return their results in any order.
"""
from checker import check, summary, t


def subsets(items):
    """Every possible subset, including the empty one.

    [1, 2] -> [[], [1], [2], [1, 2]]

    Hint: for each item there are two choices, take it or leave it.
    """
    # YOUR CODE HERE
    pass


def permutations(items):
    """Every ordering of the items (all unique). No itertools.

    [1, 2, 3] -> [[1, 2, 3], [1, 3, 2], [2, 1, 3], ...]
    """
    # YOUR CODE HERE
    pass


def phone_letters(digits):
    """Every word an old phone keypad could spell for these digits.
    "" gives [].

    "23" -> ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    """
    # YOUR CODE HERE
    pass


def combination_sum(nums, target):
    """Every combination that adds to target. You can reuse numbers. All are
    positive and unique. [2, 3] and [3, 2] count as the same one.

    [2, 3, 5], 8 -> [[2, 2, 2, 2], [2, 3, 3], [3, 5]]

    Hint: pass a start index so you never go back to earlier numbers.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(subsets, t([1, 2], out=[[], [1], [2], [1, 2]]), t([], out=[[]]), any_order="deep")
    check(permutations, t([1, 2, 3], out=[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
          t([1], out=[[1]]), any_order="outer")
    check(phone_letters, t("23", out=["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]), t("", out=[]), any_order="outer")
    check(combination_sum, t([2, 3, 5], 8, out=[[2, 2, 2, 2], [2, 3, 3], [3, 5]]), t([2], 3, out=[]), any_order="deep")
    summary()
