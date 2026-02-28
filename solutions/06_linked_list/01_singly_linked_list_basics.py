"""
Singly Linked List Basics — Warmup

Build and manipulate a singly linked list.

Exercise 1: list_to_linked(lst)
    Convert a Python list to a linked list. Return the head node, or None
    if the list is empty.

Exercise 2: linked_to_list(head)
    Convert a linked list back to a Python list.

Exercise 3: length(head)
    Return the number of nodes in the linked list.

Exercise 4: insert_at_end(head, val)
    Insert a new node with the given value at the end of the linked list.
    Return the head.

Examples:
    linked_to_list(list_to_linked([1,2,3]))     == [1,2,3]
    list_to_linked([])                           is None
    linked_to_list(None)                         == []
    length(list_to_linked([1,2,3]))              == 3
    length(None)                                 == 0
    linked_to_list(insert_at_end(
        list_to_linked([1,2]), 3))               == [1,2,3]
    linked_to_list(insert_at_end(None, 1))       == [1]

Hints:
    - Iterate through the Python list creating nodes.
    - Keep track of the head and current node.
    - For insert_at_end, traverse to the last node, then add a new node.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def list_to_linked(lst: list[int]) -> ListNode | None:
    if not lst:
        return None
    head = ListNode(lst[0])
    curr = head
    for val in lst[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head


def linked_to_list(head: ListNode | None) -> list[int]:
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


def length(head: ListNode | None) -> int:
    count = 0
    while head:
        count += 1
        head = head.next
    return count


def insert_at_end(head: ListNode | None, val: int) -> ListNode:
    new_node = ListNode(val)
    if not head:
        return new_node
    curr = head
    while curr.next:
        curr = curr.next
    curr.next = new_node
    return head


def _run_tests():
    _pass = _fail = 0

    def _check(actual, expected, desc):
        nonlocal _pass, _fail
        if actual == expected:
            _pass += 1
        else:
            _fail += 1
            print(f"  FAIL: {desc}")
            print(f"    Expected: {expected}")
            print(f"    Got:      {actual}")

    _check(linked_to_list(list_to_linked([1, 2, 3])), [1, 2, 3],
           "list_to_linked and back [1,2,3]")
    _check(list_to_linked([]), None,
           "list_to_linked([]) is None")
    _check(linked_to_list(None), [],
           "linked_to_list(None) == []")
    _check(length(list_to_linked([1, 2, 3])), 3,
           "length([1,2,3]) == 3")
    _check(length(None), 0,
           "length(None) == 0")
    _check(linked_to_list(insert_at_end(list_to_linked([1, 2]), 3)), [1, 2, 3],
           "insert_at_end([1,2], 3) == [1,2,3]")
    _check(linked_to_list(insert_at_end(None, 1)), [1],
           "insert_at_end(None, 1) == [1]")

    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
