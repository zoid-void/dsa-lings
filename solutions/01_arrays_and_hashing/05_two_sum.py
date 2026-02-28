"""
Two Sum

Given an array of integers nums and an integer target, return indices of the
two numbers such that they add up to target. You may assume that each input
would have exactly one solution, and you may not use the same element twice.
Return the answer as a list of two indices.

Examples:
  >>> two_sum([2, 7, 11, 15], 9)
  [0, 1]

  >>> two_sum([3, 2, 4], 6)
  [1, 2]

Hints:
  - For each number, the complement is target - num
  - Use a hash map to store {value: index} as you iterate
  - One-pass solution: check if complement exists before adding current
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i


def _sort(result):
    return sorted(result) if result is not None else None


def _run_tests():
    _cases = [
        (_sort(two_sum([2, 7, 11, 15], 9)), [0, 1], "two_sum([2,7,11,15], 9)"),
        (_sort(two_sum([3, 2, 4], 6)), [1, 2], "two_sum([3,2,4], 6)"),
        (_sort(two_sum([3, 3], 6)), [0, 1], "two_sum([3,3], 6)"),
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
