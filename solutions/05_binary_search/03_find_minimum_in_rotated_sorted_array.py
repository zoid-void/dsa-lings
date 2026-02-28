"""
Find Minimum in Rotated Sorted Array

Given a sorted array of unique integers that has been rotated at some unknown
pivot, find the minimum element. You must achieve O(log n) runtime.

Examples:
    find_min([3,4,5,1,2])       == 1
    find_min([4,5,6,7,0,1,2])   == 0
    find_min([11,13,15,17])     == 11
    find_min([2,1])             == 1
    find_min([1])               == 1

Hints:
    - Binary search: compare mid with right.
    - If nums[mid] > nums[right], the minimum is in the right half.
    - Otherwise, the minimum is in the left half (including mid).
"""


def find_min(nums: list[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return nums[left]


def _run_tests():
    _cases = [
        (find_min([3, 4, 5, 1, 2]), 1, "find_min([3,4,5,1,2])"),
        (find_min([4, 5, 6, 7, 0, 1, 2]), 0, "find_min([4,5,6,7,0,1,2])"),
        (find_min([11, 13, 15, 17]), 11, "find_min([11,13,15,17]) no rotation"),
        (find_min([2, 1]), 1, "find_min([2,1])"),
        (find_min([1]), 1, "find_min([1]) single element"),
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
