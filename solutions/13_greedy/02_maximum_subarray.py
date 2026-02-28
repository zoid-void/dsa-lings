"""
Maximum Subarray

Given an integer array, find the contiguous subarray (containing at least
one number) which has the largest sum and return its sum.

Examples:
    max_subarray([-2,1,-3,4,-1,2,1,-5,4]) == 6   # [4,-1,2,1]
    max_subarray([1])                      == 1
    max_subarray([5,4,-1,7,8])             == 23
    max_subarray([-1])                     == -1
    max_subarray([-2,-1])                  == -1

Hints:
    - Kadane's algorithm: track current_sum and max_sum.
    - At each element: current_sum = max(num, current_sum + num).
    - If current_sum becomes negative, reset it (or equivalently, take
      max with the current element).
"""


def max_subarray(nums: list[int]) -> int:
    current_sum = max_sum = nums[0]
    for num in nums[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    return max_sum


def _run_tests():
    _cases = [
        (max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6, "mixed array == 6"),
        (max_subarray([1]), 1, "single element == 1"),
        (max_subarray([5, 4, -1, 7, 8]), 23, "mostly positive == 23"),
        (max_subarray([-1]), -1, "single negative == -1"),
        (max_subarray([-2, -1]), -1, "all negative == -1"),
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
