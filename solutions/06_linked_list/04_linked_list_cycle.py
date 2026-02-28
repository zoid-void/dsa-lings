"""
Linked List Cycle

Given the head of a linked list, determine if the linked list has a cycle
in it. A cycle exists if some node in the list can be reached again by
continuously following the next pointer.

Examples:
    [3,2,0,-4] with no cycle       → False
    [3,2,0,-4] where -4→2 (cycle)  → True
    [1] with no cycle               → False
    [1] pointing to itself          → True

Hints:
    - Use Floyd's cycle detection: slow pointer moves 1 step, fast moves 2.
    - If they meet, there's a cycle.
    - If fast reaches None, there is no cycle.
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


def has_cycle(head: ListNode | None) -> bool:
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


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

    # Test 1: linear list, no cycle
    _check(has_cycle(list_to_linked([3, 2, 0, -4])), False,
           "[3,2,0,-4] no cycle")

    # Test 2: cycle — tail connects to index 1
    head = list_to_linked([3, 2, 0, -4])
    # Find node at index 1 (val=2) and tail (val=-4)
    node1 = head.next
    tail = head.next.next.next
    tail.next = node1  # create cycle
    _check(has_cycle(head), True,
           "[3,2,0,-4] with cycle (-4 → 2)")

    # Test 3: single node, no cycle
    _check(has_cycle(ListNode(1)), False,
           "single node, no cycle")

    # Test 4: single node pointing to itself
    node = ListNode(1)
    node.next = node
    _check(has_cycle(node), True,
           "single node pointing to itself")

    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
