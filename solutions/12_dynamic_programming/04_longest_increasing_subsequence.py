"""
Longest Increasing Subsequence
================================

Given an integer array nums, return the length of the longest strictly
increasing subsequence.

A subsequence is derived from an array by deleting some or no elements
without changing the order of the remaining elements.

Examples:
    >>> length_of_lis([10, 9, 2, 5, 3, 7, 101, 18])
    4
    >>> length_of_lis([0, 1, 0, 3, 2, 3])
    4
    >>> length_of_lis([7, 7, 7, 7, 7, 7, 7])
    1

Hints:
- dp[i] = length of LIS ending at index i
- dp[i] = max(dp[j] + 1) for all j < i where nums[j] < nums[i]
- Answer is max(dp)
"""


def length_of_lis(nums: list[int]) -> int:
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


def _run_tests():
    _cases = [
        (length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]), 4,
         "length_of_lis([10,9,2,5,3,7,101,18])"),
        (length_of_lis([0, 1, 0, 3, 2, 3]), 4,
         "length_of_lis([0,1,0,3,2,3])"),
        (length_of_lis([7, 7, 7, 7, 7, 7, 7]), 1,
         "length_of_lis([7,7,7,7,7,7,7])"),
        (length_of_lis([]), 0,
         "length_of_lis([])"),
        (length_of_lis([1]), 1,
         "length_of_lis([1])"),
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
