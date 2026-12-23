"""
04 - STRINGS AND SLICING

    s[start:stop:step]     stop is NOT included

    s = "python"
    s[:2]   -> "py"        s[-2:]  -> "on"
    s[1:4]  -> "yth"       s[::-1] -> "nohtyp"   (reversed)

    "a b c".split()        -> ["a", "b", "c"]
    "-".join(["a", "b"])   -> "a-b"
    f"{name} is {age}"     f-string

Strings can't be changed in place. To build one up, append pieces to a list
and join at the end. All the slicing works on lists too.
"""
from checker import check, summary, t


def is_palindrome(s):
    """True if s reads the same backwards, ignoring case and anything that
    isn't a letter or number.

    "Race car!" -> True

    Hint: char.isalnum()
    """
    # YOUR CODE HERE
    pass


def reverse_words(sentence):
    """Reverse the order of the words.

    "the sky is blue" -> "blue is sky the"
    """
    # YOUR CODE HERE
    pass


def rotate_right(items, k):
    """Move the last k items to the front. k can be bigger than the list.

    [1, 2, 3, 4], 1 -> [4, 1, 2, 3]
    """
    # YOUR CODE HERE
    pass


def chunk(items, size):
    """Split a list into chunks of `size`. The last one may be shorter.

    [1, 2, 3, 4, 5], 2 -> [[1, 2], [3, 4], [5]]
    """
    # YOUR CODE HERE
    pass


def compress(s):
    """Run-length encode. Leave the number off for single characters.

    "aaabcc" -> "a3bc2"
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(is_palindrome, t("Race car!", out=True), t("hello", out=False), t("", out=True))
    check(reverse_words, t("the sky is blue", out="blue is sky the"), t("hi", out="hi"))
    check(rotate_right, t([1, 2, 3, 4], 1, out=[4, 1, 2, 3]), t([1, 2, 3], 0, out=[1, 2, 3]),
          t([1, 2, 3], 5, out=[2, 3, 1]), t([], 2, out=[]))
    check(chunk, t([1, 2, 3, 4, 5], 2, out=[[1, 2], [3, 4], [5]]), t([], 3, out=[]))
    check(compress, t("aaabcc", out="a3bc2"), t("abc", out="abc"), t("", out=""), t("zzzzzzzzzzzz", out="z12"))
    summary()
