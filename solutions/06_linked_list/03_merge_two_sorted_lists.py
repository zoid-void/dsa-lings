"""
Merge Two Sorted Lists

Merge two sorted linked lists into one sorted list. The list should be made
by splicing together the nodes of the first two lists.

Examples:
    merge([1,2,4], [1,3,4]) → [1,1,2,3,4,4]
    merge([], [])           → []
    merge([], [0])          → [0]

Hints:
    - Use a dummy head node to simplify the logic.
    - Compare heads of both lists, attach the smaller one.
    - Don't forget to attach the remaining list when one is exhausted.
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


def merge_two_lists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    dummy = ListNode()
    curr = dummy
    while list1 and list2:
        if list1.val <= list2.val:
            curr.next = list1
            list1 = list1.next
        else:
            curr.next = list2
            list2 = list2.next
        curr = curr.next
    curr.next = list1 if list1 else list2
    return dummy.next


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

    _check(
        linked_to_list(merge_two_lists(
            list_to_linked([1, 2, 4]), list_to_linked([1, 3, 4]))),
        [1, 1, 2, 3, 4, 4],
        "merge [1,2,4] and [1,3,4]",
    )
    _check(
        linked_to_list(merge_two_lists(None, None)),
        [],
        "merge empty lists",
    )
    _check(
        linked_to_list(merge_two_lists(None, list_to_linked([0]))),
        [0],
        "merge empty with [0]",
    )

    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
