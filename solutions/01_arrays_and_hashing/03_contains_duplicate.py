"""
Contains Duplicate

Given an integer array nums, return True if any value appears at least twice
in the array, and return False if every element is distinct.

Examples:
  >>> contains_duplicate([1, 2, 3, 1])
  True

  >>> contains_duplicate([1, 2, 3, 4])
  False

Hints:
  - A set can track seen elements in O(1) lookup time
  - Alternatively, compare len(set(nums)) with len(nums)
"""


def contains_duplicate(nums: list[int]) -> bool:
    return len(set(nums)) != len(nums)


def _run_tests():
    _cases = [
        (contains_duplicate([1, 2, 3, 1]), True, "contains_duplicate([1,2,3,1])"),
        (contains_duplicate([1, 2, 3, 4]), False, "contains_duplicate([1,2,3,4])"),
        (contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]), True, "contains_duplicate([1,1,1,3,3,4,3,2,4,2])"),
        (contains_duplicate([]), False, "contains_duplicate([])"),
        (contains_duplicate([1]), False, "contains_duplicate([1])"),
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
