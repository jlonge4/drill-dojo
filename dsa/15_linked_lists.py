"""
15 - LINKED LISTS

    class ListNode:
        def __init__(self, val, next=None):
            self.val = val
            self.next = next

You only get the head. Walk it like this:

    current = head
    while current:
        print(current.val)
        current = current.next

Three tricks cover most problems:
  - save `current.next` before you overwrite it
  - a dummy node in front, so the first node isn't a special case
  - slow and fast pointers (fast moves 2 steps for every 1)

Drawing the arrows on paper really does help.
"""
from checker import check, summary, t
from nodes import ListNode, linked, to_list


def list_values(head):
    """Return all the values as a normal list.

    1 -> 2 -> 3   gives   [1, 2, 3]
    """
    # YOUR CODE HERE
    pass


def reverse_linked_list(head):
    """Reverse the arrows and return the new head.

    1 -> 2 -> 3   gives   3 -> 2 -> 1
    """
    # YOUR CODE HERE
    pass


def middle_value(head):
    """Return the value of the middle node in one pass. With an even count,
    return the second of the two middles.

    1 -> 2 -> 3 -> 4   gives   3
    """
    # YOUR CODE HERE
    pass


def has_cycle(head):
    """True if following .next would loop forever.

    Can you do it without a set?
    """
    # YOUR CODE HERE
    pass


def remove_value(head, target):
    """Remove every node with this value and return the head.

    1 -> 2 -> 1, target 1   gives   2

    Hint: the head itself might go. ListNode(0, head) makes a dummy.
    """
    # YOUR CODE HERE
    pass


def merge_lists(a, b):
    """Merge two sorted linked lists into one sorted list, return its head.

    1 -> 4  and  2 -> 3   gives   1 -> 2 -> 3 -> 4
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    loop = linked(1, 2, 3)
    loop.next.next.next = loop.next  # 3 points back to 2

    check(list_values, t(linked(1, 2, 3), out=[1, 2, 3]), t(None, out=[]))
    check(reverse_linked_list, t(linked(1, 2, 3), out=[3, 2, 1]), t(linked(1), out=[1]), t(None, out=None), convert=to_list)
    check(middle_value, t(linked(1, 2, 3), out=2), t(linked(1, 2, 3, 4), out=3), t(linked(1), out=1))
    check(has_cycle, t(loop, out=True), t(linked(1, 2, 2), out=False), t(None, out=False))
    check(remove_value, t(linked(1, 2, 1), 1, out=[2]), t(linked(1, 2, 2, 3), 2, out=[1, 3]),
          t(linked(1, 1), 1, out=None), convert=to_list)
    check(merge_lists, t(linked(1, 4), linked(2, 3), out=[1, 2, 3, 4]), t(None, linked(1), out=[1]), convert=to_list)
    summary()
