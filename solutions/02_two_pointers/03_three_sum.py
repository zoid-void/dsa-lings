"""
Three Sum

Given an integer array nums, return all triplets [nums[i], nums[j], nums[k]]
such that i != j != k and nums[i] + nums[j] + nums[k] == 0.
The solution set must not contain duplicate triplets.

Function: three_sum(nums: list[int]) -> list[list[int]]

Examples:
  three_sum([-1, 0, 1, 2, -1, -4]) → [[-1, -1, 2], [-1, 0, 1]]
  three_sum([0, 1, 1])              → []
  three_sum([0, 0, 0])              → [[0, 0, 0]]

Hints:
  - Sort the array first.
  - Fix one element, then use two pointers for the remaining two.
  - Skip duplicates to avoid duplicate triplets.
"""


def three_sum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            s = nums[i] + nums[left] + nums[right]
            if s == 0:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif s < 0:
                left += 1
            else:
                right -= 1
    return result


def _run_tests():
    _cases = [
        (
            sorted([sorted(t) for t in (three_sum([-1, 0, 1, 2, -1, -4]) or [])]),
            [[-1, -1, 2], [-1, 0, 1]],
            "three_sum([-1,0,1,2,-1,-4])",
        ),
        (three_sum([0, 1, 1]), [], "three_sum([0,1,1])"),
        (three_sum([0, 0, 0]), [[0, 0, 0]], "three_sum([0,0,0])"),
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
