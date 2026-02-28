"""
Reorder List

Given a singly linked list:
    L0 → L1 → … → Ln-1 → Ln

Reorder it to:
    L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → …

You must modify the list in-place (do not return a new list).

Examples:
    [1,2,3,4]   → [1,4,2,3]
    [1,2,3,4,5] → [1,5,2,4,3]
    [1]         → [1]

Hints:
    - Three steps:
        1) Find the middle of the list with slow/fast pointers.
        2) Reverse the second half.
        3) Merge the two halves by alternating nodes.
    - This combines reverse_linked_list and merge concepts!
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


def reorder_list(head: ListNode | None) -> None:
    if not head or not head.next:
        return

    # Find the middle
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # Reverse second half
    second = slow.next
    slow.next = None
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt
    second = prev

    # Merge two halves
    first = head
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second
        second.next = tmp1
        first = tmp1
        second = tmp2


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

    # Test 1: even length
    l1 = list_to_linked([1, 2, 3, 4])
    reorder_list(l1)
    _check(linked_to_list(l1), [1, 4, 2, 3], "reorder [1,2,3,4]")

    # Test 2: odd length
    l2 = list_to_linked([1, 2, 3, 4, 5])
    reorder_list(l2)
    _check(linked_to_list(l2), [1, 5, 2, 4, 3], "reorder [1,2,3,4,5]")

    # Test 3: single element
    l3 = list_to_linked([1])
    reorder_list(l3)
    _check(linked_to_list(l3), [1], "reorder [1]")

    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
