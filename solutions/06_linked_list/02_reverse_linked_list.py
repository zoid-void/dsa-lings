"""
Reverse Linked List

Given the head of a singly linked list, reverse the list and return the
reversed list's head.

Examples:
    reverse_list([1,2,3,4,5]) → [5,4,3,2,1]
    reverse_list([1,2])       → [2,1]
    reverse_list(None)        → None

Hints:
    - Use three pointers: prev, curr, next.
    - At each step: save next, point curr.next to prev, advance prev and curr.
    - Return prev when curr is None.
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


def reverse_list(head: ListNode | None) -> ListNode | None:
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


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

    _check(linked_to_list(reverse_list(list_to_linked([1, 2, 3, 4, 5]))),
           [5, 4, 3, 2, 1], "reverse [1,2,3,4,5]")
    _check(linked_to_list(reverse_list(list_to_linked([1, 2]))),
           [2, 1], "reverse [1,2]")
    _check(reverse_list(None), None, "reverse None")

    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
