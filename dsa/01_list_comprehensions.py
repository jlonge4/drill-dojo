"""
01 - LIST COMPREHENSIONS

    [expression for item in iterable]                 transform
    [expression for item in iterable if condition]    transform + filter
    [a if condition else b for item in iterable]      choose a value per item

An `if` at the END filters items out. An `if/else` at the FRONT keeps every
item but picks what it becomes.

    [n * n for n in [1, 2, 3]]                  -> [1, 4, 9]
    [n for n in [1, 2, 3] if n > 1]             -> [2, 3]
    ["hi" if n > 1 else "lo" for n in [1, 2]]   -> ["lo", "hi"]

Try to do each of these in one line.
"""
from checker import check, summary, t


def double_all(nums):
    """Return a new list with every number doubled.

    [1, 2, 3] -> [2, 4, 6]
    """
    # YOUR CODE HERE
    pass


def only_evens(nums):
    """Keep only the even numbers.

    [1, 2, 3, 4] -> [2, 4]
    """
    # YOUR CODE HERE
    pass


def long_words_upper(words, n):
    """Uppercase the words LONGER than n characters, drop the rest.

    ["hi", "hello", "hey"], 2 -> ["HELLO", "HEY"]
    """
    # YOUR CODE HERE
    pass


def clamp_negatives(nums):
    """Replace negative numbers with 0, keep everything else.

    [3, -1, 5] -> [3, 0, 5]
    """
    # YOUR CODE HERE
    pass


def flatten(grid):
    """Flatten a list of lists into one list.

    [[1, 2], [3]] -> [1, 2, 3]

    Hint: you can chain two `for`s. They read in the same order as nested loops.
    """
    # YOUR CODE HERE
    pass


def make_grid(rows, cols):
    """Build a rows x cols grid of zeros. Each row must be its own list.

    2, 3 -> [[0, 0, 0], [0, 0, 0]]

    Watch out: [[0] * cols] * rows looks right but repeats the SAME row, so
    changing one row changes all of them.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    def rows_are_independent():
        grid = make_grid(2, 2)
        grid[0][0] = 9
        return grid

    check(double_all, t([1, 2, 3], out=[2, 4, 6]), t([], out=[]), t([-1, 0], out=[-2, 0]))
    check(only_evens, t([1, 2, 3, 4], out=[2, 4]), t([1, 3], out=[]), t([0, -2], out=[0, -2]))
    check(long_words_upper, t(["hi", "hello", "hey"], 2, out=["HELLO", "HEY"]), t(["a"], 1, out=[]))
    check(clamp_negatives, t([3, -1, 5], out=[3, 0, 5]), t([-1, -2], out=[0, 0]))
    check(flatten, t([[1, 2], [3]], out=[1, 2, 3]), t([[], [1], []], out=[1]))
    check(make_grid, t(2, 3, out=[[0, 0, 0], [0, 0, 0]]), t(1, 1, out=[[0]]))
    check(rows_are_independent, t(out=[[9, 0], [0, 0]]), uses=[make_grid])
    summary()
