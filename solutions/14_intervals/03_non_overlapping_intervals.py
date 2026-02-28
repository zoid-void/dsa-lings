"""
Non-overlapping Intervals

Given an array of intervals, return the minimum number of intervals you
need to remove to make the rest of the intervals non-overlapping.

Examples:
    erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]]) == 1
    erase_overlap_intervals([[1,2],[1,2],[1,2]])       == 2
    erase_overlap_intervals([[1,2],[2,3]])              == 0
    erase_overlap_intervals([])                         == 0

Hints:
    - Sort by end time (greedy: keep intervals that end earliest).
    - Track the end of the last kept interval.
    - If the current interval starts before the last end, it overlaps →
      remove it (increment count).
"""


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    count = 0
    last_end = intervals[0][1]
    for start, end in intervals[1:]:
        if start < last_end:
            count += 1
        else:
            last_end = end
    return count


def _run_tests():
    _cases = [
        (erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]), 1, "remove one overlap"),
        (erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]), 2, "remove duplicate overlaps"),
        (erase_overlap_intervals([[1, 2], [2, 3]]), 0, "no overlaps"),
        (erase_overlap_intervals([]), 0, "empty list"),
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
