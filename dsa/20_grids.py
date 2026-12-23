"""
20 - GRIDS ARE GRAPHS TOO

Each cell is a node and its neighbors are up, down, left and right.

    for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:      stay on the board
            ...

Negative indexes don't crash in Python, they wrap to the other side. So the
bounds check matters. Store visited cells as (r, c) tuples.
"""
from collections import deque

from checker import check, summary, t


def neighbors(grid, r, c):
    """Return the (row, col) tuples next to this cell that are on the board,
    in any order.
    """
    # YOUR CODE HERE
    pass


def count_islands(grid):
    """Count groups of connected 1s (0 is water). Diagonals don't connect.

    [[1, 1, 0],
     [0, 0, 1]] -> 2
    """
    # YOUR CODE HERE
    pass


def biggest_island(grid):
    """Size of the largest island, or 0 if there are none."""
    # YOUR CODE HERE
    pass


def flood_fill(grid, r, c, color):
    """The paint bucket tool. Recolor the cell at (r, c) and every connected
    cell that has the same original color. Return the grid.

    Watch out for when the new color equals the old one.
    """
    # YOUR CODE HERE
    pass


def maze_steps(maze):
    """Fewest steps from the top left to the bottom right, or -1. 0 is open,
    1 is a wall. Both corners are open.

    [[0, 1],
     [0, 0]] -> 2
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    islands = [[1, 1, 0, 0], [0, 1, 0, 1], [0, 0, 0, 1], [1, 0, 0, 0]]
    check(neighbors, t([[0, 0], [0, 0]], 0, 0, out=[(0, 1), (1, 0)]),
          t([[0] * 3] * 3, 1, 1, out=[(0, 1), (1, 0), (1, 2), (2, 1)]), t([[0]], 0, 0, out=[]), any_order="outer")
    check(count_islands, t([[1, 1, 0], [0, 0, 1]], out=2), t(islands, out=3), t([[0]], out=0))
    check(biggest_island, t(islands, out=3), t([[0]], out=0), t([[1, 0], [0, 1]], out=1))
    check(flood_fill, t([[1, 1], [0, 1]], 0, 0, 5, out=[[5, 5], [0, 5]]), t([[1, 0, 1]], 0, 0, 2, out=[[2, 0, 1]]),
          t([[3, 3]], 0, 0, 3, out=[[3, 3]]))
    check(maze_steps, t([[0, 1], [0, 0]], out=2), t([[0, 1], [1, 0]], out=-1), t([[0]], out=0),
          t([[0, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 1], [0, 0, 0]], out=10))
    summary()
