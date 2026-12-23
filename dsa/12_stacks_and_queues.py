"""
12 - STACKS AND QUEUES

  Stack: last in, first out. A plain list.
        stack.append(x)     stack.pop()     stack[-1]  (peek)

  Queue: first in, first out. Use deque, since list.pop(0) is O(n).
        from collections import deque
        queue = deque([1, 2])
        queue.append(x)     queue.popleft()

Reach for a stack when the MOST RECENT unfinished thing matters: matching
brackets, undo, nested structures. DFS uses a stack, BFS uses a queue.
"""
from collections import deque

from checker import check, summary, t


def valid_brackets(s):
    """True if every bracket closes in the right order. s only has ()[]{}.

    "([]{})" -> True      "(]" -> False
    """
    # YOUR CODE HERE
    pass


def remove_adjacent_pairs(s):
    """Keep removing two equal letters that sit side by side until you can't.

    "abbaca" -> "ca"      (bb goes, then aa)
    """
    # YOUR CODE HERE
    pass


def eval_postfix(tokens):
    """Evaluate math where the operator comes AFTER its two numbers.
    Operators are + - *

    ["2", "1", "+", "3", "*"] -> 9      ((2 + 1) * 3)
    """
    # YOUR CODE HERE
    pass


def hot_potato(names, k):
    """Kids stand in a line. Move the front kid to the back k times, then the
    kid now at the front is out. Repeat until one is left. Return the winner.

    ["a", "b", "c"], 1 -> "c"      (b out, then a out)
    """
    # YOUR CODE HERE
    pass


def days_until_warmer(temps):
    """For each day, how many days until a warmer one? 0 if there isn't one.

    [70, 71, 69, 75] -> [1, 2, 1, 0]

    Hint: keep a stack of indexes still waiting for a warmer day.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    check(valid_brackets, t("([]{})", out=True), t("(]", out=False), t("((", out=False), t(")", out=False), t("", out=True))
    check(remove_adjacent_pairs, t("abbaca", out="ca"), t("aa", out=""), t("abc", out="abc"))
    check(eval_postfix, t(["2", "1", "+", "3", "*"], out=9), t(["5", "3", "-"], out=2), t(["7"], out=7))
    check(hot_potato, t(["a", "b", "c"], 1, out="c"), t(["a"], 5, out="a"), t(["a", "b", "c"], 0, out="c"),
          t(["a", "b", "c", "d"], 2, out="a"))
    check(days_until_warmer, t([70, 71, 69, 75], out=[1, 2, 1, 0]), t([3, 2, 1], out=[0, 0, 0]), t([], out=[]))
    summary()
