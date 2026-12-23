"""Node classes and builders for the linked list and tree lessons."""
from collections import deque


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        parts, seen, node = [], set(), self
        while node:
            if id(node) in seen:
                parts.append(f"(cycle back to {node.val})")
                break
            seen.add(id(node))
            parts.append(str(node.val))
            node = node.next
        return " -> ".join(parts)


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        if not self.left and not self.right:
            return f"({self.val})"
        return f"({self.val} L={self.left} R={self.right})"


def linked(*values):
    """linked(1, 2, 3) builds 1 -> 2 -> 3 and returns the head."""
    head = None
    for val in reversed(values):
        head = ListNode(val, head)
    return head


def to_list(head):
    """Turn a linked list back into a normal list."""
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


def tree(*values):
    """Build a tree level by level, None = no node there.

    tree(1, 2, 3, None, 4)  ->      1
                                   / \\
                                  2   3
                                   \\
                                    4
    """
    if not values:
        return None
    root = TreeNode(values[0])
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root
