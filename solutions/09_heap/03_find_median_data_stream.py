"""
Find Median from Data Stream

Design a data structure that supports adding integers and finding the current
median efficiently.

Implement the MedianFinder class:
  add_num(num)   → Add an integer to the data structure.
  find_median()  → Return the median of all added numbers as a float.
                    If even count, return the average of the two middle values.

Example:
  mf = MedianFinder()
  mf.add_num(1)
  mf.add_num(2)
  mf.find_median()  → 1.5   (median of [1, 2])
  mf.add_num(3)
  mf.find_median()  → 2.0   (median of [1, 2, 3])

Hints:
  - Use two heaps: a max heap for the lower half, a min heap for the upper half
  - Python only has a min heap (heapq), so negate values for the max heap
  - Keep heaps balanced: sizes should differ by at most 1
  - If sizes are equal, median = average of both tops
  - If one heap is larger, median = top of the larger heap
"""

import heapq


class MedianFinder:
    def __init__(self):
        self.max_heap = []  # lower half (negated)
        self.min_heap = []  # upper half

    def add_num(self, num):
        heapq.heappush(self.max_heap, -num)
        heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        if len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))

    def find_median(self):
        if len(self.max_heap) > len(self.min_heap):
            return float(-self.max_heap[0])
        return (-self.max_heap[0] + self.min_heap[0]) / 2.0


def _run_tests():
    _pass = _fail = 0

    def _check(result, expected, desc):
        nonlocal _pass, _fail
        if result == expected:
            _pass += 1
        else:
            _fail += 1
            print(f"  FAIL: {desc}")
            print(f"    Expected: {expected}")
            print(f"    Got:      {result}")

    mf = MedianFinder()
    mf.add_num(1)
    mf.add_num(2)
    _check(mf.find_median(), 1.5, "median of [1, 2]")
    mf.add_num(3)
    _check(mf.find_median(), 2.0, "median of [1, 2, 3]")

    mf2 = MedianFinder()
    mf2.add_num(5)
    _check(mf2.find_median(), 5.0, "median of [5]")

    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
