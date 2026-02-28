"""
House Robber
=============

You are a professional robber planning to rob houses along a street. Each
house has a certain amount of money stashed. Adjacent houses have security
systems connected — if two adjacent houses are broken into on the same night,
the police will be contacted.

Given an integer array nums representing the amount of money of each house,
return the maximum amount of money you can rob tonight without alerting the
police.

Examples:
    >>> rob([1, 2, 3, 1])
    4
    >>> rob([2, 7, 9, 3, 1])
    12

Hints:
- dp[i] = max money robbing houses 0..i
- dp[i] = max(dp[i-1], dp[i-2] + nums[i])
- Can optimize to O(1) space with two variables
"""


def rob(nums: list[int]) -> int:
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    prev2, prev1 = 0, 0
    for num in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + num)
    return prev1


def _run_tests():
    _cases = [
        (rob([1, 2, 3, 1]), 4, "rob([1,2,3,1])"),
        (rob([2, 7, 9, 3, 1]), 12, "rob([2,7,9,3,1])"),
        (rob([2, 1, 1, 2]), 4, "rob([2,1,1,2])"),
        (rob([]), 0, "rob([])"),
        (rob([5]), 5, "rob([5])"),
        (rob([1, 2]), 2, "rob([1,2])"),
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
