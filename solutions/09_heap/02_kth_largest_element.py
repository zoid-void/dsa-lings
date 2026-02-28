"""
Kth Largest Element in an Array

Find the kth largest element in an unsorted array. Note that it is the kth
largest in sorted order, not the kth distinct element.

Examples:
  find_kth_largest([3, 2, 1, 5, 6, 4], 2) → 5
      Sorted: [1, 2, 3, 4, 5, 6] → 2nd largest is 5

  find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) → 4
      Sorted: [1, 2, 2, 3, 3, 4, 5, 5, 6] → 4th largest is 4

Hints:
  - Use a min heap of size k
  - Iterate through nums: push each element; if heap size > k, pop the smallest
  - After processing all elements, the top of the heap is the kth largest
  - Python's heapq is a min heap
"""

import heapq


def find_kth_largest(nums, k):
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def _run_tests():
    _cases = [
        (find_kth_largest([3, 2, 1, 5, 6, 4], 2), 5, "2nd largest of [3,2,1,5,6,4]"),
        (find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4, "4th largest"),
        (find_kth_largest([1], 1), 1, "single element"),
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
