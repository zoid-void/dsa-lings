"""
Missing Number

Given an array containing n distinct numbers taken from 0, 1, 2, ..., n,
return the one number in the range that is missing from the array.

Examples:
    missing_number([3, 0, 1])                   == 2
    missing_number([0, 1])                       == 2
    missing_number([9,6,4,2,3,5,7,0,1])          == 8
    missing_number([0])                          == 1

Hints:
    - XOR approach: XOR all numbers 0 to n, then XOR with all elements in
      the array. The result is the missing number.
    - Why? a XOR a = 0, and a XOR 0 = a. All paired numbers cancel out.
    - Alternative: sum(0..n) - sum(nums).
"""


def missing_number(nums: list[int]) -> int:
    n = len(nums)
    result = n
    for i in range(n):
        result ^= i ^ nums[i]
    return result


def _run_tests():
    _cases = [
        (missing_number([3, 0, 1]), 2, "missing_number([3,0,1]) == 2"),
        (missing_number([0, 1]), 2, "missing_number([0,1]) == 2"),
        (missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]), 8, "missing_number large == 8"),
        (missing_number([0]), 1, "missing_number([0]) == 1"),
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
