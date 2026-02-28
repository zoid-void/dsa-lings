"""
Container With Most Water

Given n non-negative integers representing heights of vertical lines, find two
lines that together with the x-axis form a container that holds the most water.
Return the maximum amount of water.

Function: max_area(height: list[int]) -> int

Examples:
  max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) → 49
  max_area([1, 1])                        → 1
  max_area([4, 3, 2, 1, 4])              → 16
  max_area([1, 2, 1])                    → 2

Hints:
  - Use two pointers starting at the widest container.
  - The area is min(height[left], height[right]) * (right - left).
  - Move the pointer with the shorter line inward (greedy choice).
"""


def max_area(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        area = min(height[left], height[right]) * (right - left)
        best = max(best, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best


def _run_tests():
    _cases = [
        (max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49, "max_area([1,8,6,2,5,4,8,3,7])"),
        (max_area([1, 1]), 1, "max_area([1,1])"),
        (max_area([4, 3, 2, 1, 4]), 16, "max_area([4,3,2,1,4])"),
        (max_area([1, 2, 1]), 2, "max_area([1,2,1])"),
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
