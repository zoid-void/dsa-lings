"""
Heap Basics — Python's heapq Module

A heap (priority queue) efficiently gives you the smallest (min-heap) or
largest (max-heap) element. Python's `heapq` module provides a min-heap.

Implement:
  k_smallest(nums, k)         → Return the k smallest elements in sorted order.
  merge_sorted_lists(lists)   → Merge multiple sorted lists into one sorted list.

Examples:
  k_smallest([3, 1, 4, 1, 5, 9], 3) → [1, 1, 3]
  merge_sorted_lists([[1,4,7], [2,5,8], [3,6,9]]) → [1,2,3,4,5,6,7,8,9]

Hints:
  - heapq.nsmallest(k, nums) exists, but try implementing with a heap:
      push all elements, then pop k times.
  - For merge: use a min heap with (value, list_index, element_index).
      Pop the smallest, then push the next element from that same list.
  - heapq.heappush(heap, item) and heapq.heappop(heap) are your friends.
"""

import heapq


def k_smallest(nums, k):
    heapq.heapify(nums)
    return [heapq.heappop(nums) for _ in range(k)]


def merge_sorted_lists(lists):
    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))
    result = []
    while heap:
        val, li, ei = heapq.heappop(heap)
        result.append(val)
        if ei + 1 < len(lists[li]):
            heapq.heappush(heap, (lists[li][ei + 1], li, ei + 1))
    return result


def _run_tests():
    _cases = [
        (k_smallest([3, 1, 4, 1, 5, 9], 3), [1, 1, 3], "3 smallest of [3,1,4,1,5,9]"),
        (k_smallest([5, 2, 8], 1), [2], "1 smallest of [5,2,8]"),
        (
            merge_sorted_lists([[1, 4, 7], [2, 5, 8], [3, 6, 9]]),
            [1, 2, 3, 4, 5, 6, 7, 8, 9],
            "merge three sorted lists",
        ),
        (merge_sorted_lists([[1], [3], [2]]), [1, 2, 3], "merge single-element lists"),
        (merge_sorted_lists([]), [], "merge empty input"),
    ]
    _pass = _fail = 0
    for _result, _expected, _desc in _cases:
        if _result == _expected:
            _pass += 1
        else:
            _fail += 1
            print(f"  FAIL: {_desc}")
            print(f"    Expected: {_expected}")
            print(f"    Got:      {_result}")
    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
