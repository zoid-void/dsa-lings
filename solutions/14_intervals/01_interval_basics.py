"""
Interval Basics — Learn interval operations.

1) is_overlapping(a, b)
   Given two intervals [start, end], return True if they overlap.
   Touching intervals (e.g. [1,3] and [3,5]) count as overlapping.

   Examples:
       is_overlapping([1,3], [2,4]) == True
       is_overlapping([1,3], [4,6]) == False
       is_overlapping([1,5], [2,3]) == True
       is_overlapping([1,3], [3,5]) == True

2) merge_overlapping(intervals)
   Given a list of intervals, merge all overlapping intervals and return
   the result sorted by start time.

   Examples:
       merge_overlapping([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
       merge_overlapping([[1,4],[4,5]])                == [[1,5]]
       merge_overlapping([[1,4],[0,4]])                == [[0,4]]
       merge_overlapping([])                           == []

Hints:
    - Two intervals overlap if a.start <= b.end AND b.start <= a.end.
    - To merge: sort by start time, then iterate and merge with previous
      if overlapping.
    - When merging, extend end = max(end, interval.end).
"""


def is_overlapping(a: list[int], b: list[int]) -> bool:
    return a[0] <= b[1] and b[0] <= a[1]


def merge_overlapping(intervals: list[list[int]]) -> list[list[int]]:
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def _run_tests():
    _cases = [
        (is_overlapping([1, 3], [2, 4]), True, "overlapping [1,3] [2,4]"),
        (is_overlapping([1, 3], [4, 6]), False, "non-overlapping [1,3] [4,6]"),
        (is_overlapping([1, 5], [2, 3]), True, "contained [1,5] [2,3]"),
        (is_overlapping([1, 3], [3, 5]), True, "touching [1,3] [3,5]"),
        (merge_overlapping([[1, 3], [2, 6], [8, 10], [15, 18]]), [[1, 6], [8, 10], [15, 18]], "merge standard"),
        (merge_overlapping([[1, 4], [4, 5]]), [[1, 5]], "merge touching"),
        (merge_overlapping([[1, 4], [0, 4]]), [[0, 4]], "merge unsorted"),
        (merge_overlapping([]), [], "merge empty"),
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
