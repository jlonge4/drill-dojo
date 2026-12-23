"""
17 - TREES: BREADTH-FIRST SEARCH

BFS visits level by level, using a queue:

    queue = deque([root])
    while queue:
        node = queue.popleft()
        ...use node...
        if node.left:  queue.append(node.left)
        if node.right: queue.append(node.right)

To handle one full level at a time, freeze the size first:

    while queue:
        for _ in range(len(queue)):      only the nodes on this level
            node = queue.popleft()
            ...

Use BFS when the question mentions levels, or the nearest something.
Don't forget the empty tree.
"""
from collections import deque

from checker import check, summary, t
from nodes import tree


def bfs_values(root):
    """All values, top to bottom, left to right, in one flat list."""
    # YOUR CODE HERE
    pass


def tree_levels(root):
    """One list per level.

        1
       / \\
      2   3     -> [[1], [2, 3]]
    """
    # YOUR CODE HERE
    pass


def right_side_view(root):
    """Standing to the right of the tree, which value do you see on each
    level? (The last one on each level.)

    tree(1, 2, 3, None, 4) -> [1, 3, 4]
    """
    # YOUR CODE HERE
    pass


def min_depth(root):
    """Number of nodes on the SHORTEST path from the root to a leaf.
    An empty tree is 0.

    Why is BFS nicer than DFS here?
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    sample = tree(1, 2, 3, None, 4)
    check(bfs_values, t(sample, out=[1, 2, 3, 4]), t(None, out=[]))
    check(tree_levels, t(sample, out=[[1], [2, 3], [4]]), t(None, out=[]))
    check(right_side_view, t(sample, out=[1, 3, 4]), t(tree(1, 2), out=[1, 2]), t(None, out=[]))
    check(min_depth, t(sample, out=2), t(tree(1, 2), out=2), t(tree(1), out=1), t(None, out=0))
    summary()
