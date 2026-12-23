"""
16 - TREES: DEPTH-FIRST SEARCH

    class TreeNode:
        def __init__(self, val, left=None, right=None): ...

DFS goes all the way down one side before trying the other. With recursion:

    def tree_sum(root):
        if root is None:                                    base case
            return 0
        return root.val + tree_sum(root.left) + tree_sum(root.right)

For nearly every tree problem, ask:
  1. What's the answer for an empty tree?
  2. If my children give me their answers, how do I make mine?

In tests, tree(1, 2, 3, None, 4) lists nodes level by level:

        1
       / \\
      2   3
       \\
        4
"""
from checker import check, summary, t
from nodes import tree


def count_nodes(root):
    """How many nodes are in the tree?"""
    # YOUR CODE HERE
    pass


def max_depth(root):
    """Number of nodes on the longest path from the root down to a leaf."""
    # YOUR CODE HERE
    pass


def tree_includes(root, target):
    """True if target is anywhere in the tree."""
    # YOUR CODE HERE
    pass


def inorder(root):
    """Return values in order: everything left, then this node, then right.

        2
       / \\
      1   3     -> [1, 2, 3]
    """
    # YOUR CODE HERE
    pass


def invert_tree(root):
    """Mirror the tree (swap left and right everywhere) and return the root."""
    # YOUR CODE HERE
    pass


def has_path_sum(root, target):
    """True if some path from the root to a LEAF adds up to target.
    A leaf has no children. An empty tree has no paths.

    Hint: pass down how much is left to find.
    """
    # YOUR CODE HERE
    pass


def is_valid_bst(root):
    """In a binary search tree, EVERYTHING to the left of a node is smaller
    and EVERYTHING to the right is bigger. True if this tree follows that.

    Hint: checking only the direct children isn't enough. Pass down a low and
    a high limit, using an inner helper function.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    sample = tree(1, 2, 3, None, 4)
    check(count_nodes, t(sample, out=4), t(None, out=0))
    check(max_depth, t(sample, out=3), t(tree(1), out=1), t(None, out=0))
    check(tree_includes, t(sample, 4, out=True), t(sample, 9, out=False), t(None, 1, out=False))
    check(inorder, t(tree(2, 1, 3), out=[1, 2, 3]), t(sample, out=[2, 4, 1, 3]), t(None, out=[]))
    check(invert_tree, t(tree(1, 2, 3), out="(1 L=(3) R=(2))"), t(sample, out="(1 L=(3) R=(2 L=(4) R=None))"),
          t(None, out=None), convert=repr)
    check(has_path_sum, t(sample, 7, out=True), t(sample, 4, out=True), t(sample, 3, out=False), t(None, 0, out=False))
    check(is_valid_bst, t(tree(5, 3, 8, 1, 4), out=True), t(tree(5, 6, 8), out=False),
          t(tree(5, 3, 8, None, None, 4, 9), out=False), t(None, out=True))
    summary()
