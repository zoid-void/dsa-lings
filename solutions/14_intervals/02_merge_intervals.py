"""
Merge Intervals

Given an array of intervals where intervals[i] = [start_i, end_i], merge
all overlapping intervals and return the non-overlapping intervals that
cover all the intervals in the input.

Examples:
    merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    merge([[1,4],[4,5]])                == [[1,5]]
    merge([[1,4],[0,1]])                == [[0,4]]
    merge([[1,4],[2,3]])                == [[1,4]]

Hints:
    - Sort intervals by start time.
    - Initialize result with the first interval.
    - For each interval: if it overlaps with last in result, merge them;
      else append.
"""


def merge(intervals: list[list[int]]) -> list[list[int]]:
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
        (merge([[1, 3], [2, 6], [8, 10], [15, 18]]), [[1, 6], [8, 10], [15, 18]], "standard merge"),
        (merge([[1, 4], [4, 5]]), [[1, 5]], "touching intervals"),
        (merge([[1, 4], [0, 1]]), [[0, 4]], "unsorted input"),
        (merge([[1, 4], [2, 3]]), [[1, 4]], "contained interval"),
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
