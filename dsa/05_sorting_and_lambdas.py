"""
05 - SORTING AND LAMBDAS

    sorted(items)       returns a NEW list
    items.sort()        sorts in place and returns None (classic gotcha)

`key` is a function that says what to sort BY:

    sorted(words, key=len)
    sorted(people, key=lambda p: p["age"], reverse=True)

Return a tuple from the key to break ties. Negate a number to flip its order:

    sorted(words, key=lambda w: (-len(w), w))    longest first, then A-Z

min() and max() take `key` too. Sorting is O(n log n).
"""
from checker import check, summary, t


def sort_by_last_letter(words):
    """Sort words by their last letter.

    ["abc", "bca", "cab"] -> ["bca", "cab", "abc"]
    """
    # YOUR CODE HERE
    pass


def oldest_person(people):
    """Return the NAME of the oldest person.

    [{"name": "Ana", "age": 30}, {"name": "Bo", "age": 41}] -> "Bo"
    """
    # YOUR CODE HERE
    pass


def leaderboard(scores):
    """Take {name: score}. Return names by highest score, ties alphabetical.

    {"bo": 5, "ana": 5, "cy": 9} -> ["cy", "ana", "bo"]
    """
    # YOUR CODE HERE
    pass


def top_k_words(words, k):
    """Return the k most common words, most common first, ties alphabetical.

    ["b", "a", "b", "c"], 2 -> ["b", "a"]
    """
    # YOUR CODE HERE
    pass


def merge_intervals(intervals):
    """Merge overlapping [start, end] ranges. Touching counts as overlapping.
    Return them sorted by start.

    [[8, 9], [1, 3], [2, 5]] -> [[1, 5], [8, 9]]

    Hint: once sorted by start, you only compare with the last merged range.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(sort_by_last_letter, t(["abc", "bca", "cab"], out=["bca", "cab", "abc"]))
    check(oldest_person, t([{"name": "Ana", "age": 30}, {"name": "Bo", "age": 41}], out="Bo"))
    check(leaderboard, t({"bo": 5, "ana": 5, "cy": 9}, out=["cy", "ana", "bo"]), t({}, out=[]))
    check(top_k_words, t(["b", "a", "b", "c"], 2, out=["b", "a"]), t(["x"], 1, out=["x"]))
    check(merge_intervals, t([[8, 9], [1, 3], [2, 5]], out=[[1, 5], [8, 9]]),
          t([[1, 10], [2, 3]], out=[[1, 10]]), t([[1, 2], [2, 3]], out=[[1, 3]]), t([], out=[]))
    summary()
