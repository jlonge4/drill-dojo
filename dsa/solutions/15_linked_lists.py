"""Solutions for 15_linked_lists.py (one good way, not the only way)."""
from nodes import ListNode


def list_values(head):
    values = []
    current = head
    while current:
        values.append(current.val)
        current = current.next
    return values


def reverse_linked_list(head):
    previous = None
    current = head
    while current:
        following = current.next   # save it
        current.next = previous    # flip the arrow
        previous = current
        current = following
    return previous


def middle_value(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow.val


def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:  # on a loop, fast always catches slow
            return True
    return False


def remove_value(head, target):
    dummy = ListNode(0, head)
    current = dummy
    while current.next:
        if current.next.val == target:
            current.next = current.next.next  # skip it, and don't advance yet
        else:
            current = current.next
    return dummy.next


def merge_lists(a, b):
    dummy = tail = ListNode(0)
    while a and b:
        if a.val <= b.val:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next
