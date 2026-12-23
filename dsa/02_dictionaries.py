"""
02 - DICTIONARIES

    ages = {"ana": 30}
    ages["bo"] = 25               add or overwrite
    ages["zed"]                   KeyError if missing
    ages.get("zed", 0)            0 if missing, no error
    "ana" in ages                 checks KEYS, O(1) on average

    for name, age in ages.items():     loop over keys and values
    {k: v * 2 for k, v in ages.items()}   dict comprehension

The counting pattern you'll use forever:

    counts[x] = counts.get(x, 0) + 1
"""
from checker import check, summary, t


def count_letters(s):
    """Count how many times each character appears.

    "aab" -> {"a": 2, "b": 1}
    """
    # YOUR CODE HERE
    pass


def word_lengths(words):
    """Map each word to its length, using a dict comprehension.

    ["hi", "hello"] -> {"hi": 2, "hello": 5}
    """
    # YOUR CODE HERE
    pass


def invert(d):
    """Swap keys and values. Assume the values are unique.

    {"a": 1, "b": 2} -> {1: "a", 2: "b"}
    """
    # YOUR CODE HERE
    pass


def group_by_first_letter(words):
    """Group words by their first letter, keeping their order.

    ["apple", "bat", "ant"] -> {"a": ["apple", "ant"], "b": ["bat"]}
    """
    # YOUR CODE HERE
    pass


def merge_totals(a, b):
    """Combine two dicts of numbers, adding values when a key is in both.

    {"x": 1, "y": 2}, {"y": 3} -> {"x": 1, "y": 5}
    """
    # YOUR CODE HERE
    pass


def most_frequent(items):
    """Return the item that appears most. On a tie, the one seen first wins.

    ["a", "b", "b"] -> "b"
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(count_letters, t("aab", out={"a": 2, "b": 1}), t("", out={}))
    check(word_lengths, t(["hi", "hello"], out={"hi": 2, "hello": 5}), t([], out={}))
    check(invert, t({"a": 1, "b": 2}, out={1: "a", 2: "b"}), t({}, out={}))
    check(group_by_first_letter,
          t(["apple", "bat", "ant"], out={"a": ["apple", "ant"], "b": ["bat"]}), t([], out={}))
    check(merge_totals, t({"x": 1, "y": 2}, {"y": 3}, out={"x": 1, "y": 5}), t({}, {"z": 1}, out={"z": 1}))
    check(most_frequent, t(["a", "b", "b"], out="b"), t([3, 1, 1, 3], out=3))
    summary()
