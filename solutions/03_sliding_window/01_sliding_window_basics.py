"""
Sliding Window Basics — Warmup

Learn the sliding window technique with two classic problems.

1) max_sum_subarray(nums, k)
   Find the maximum sum of any contiguous subarray of size k.
   Return 0 if len(nums) < k.

   Examples:
     max_sum_subarray([2, 1, 5, 1, 3, 2], 3) → 9
     max_sum_subarray([2, 3, 4, 1, 5], 2)    → 7
     max_sum_subarray([1], 2)                 → 0

2) smallest_subarray_with_sum(nums, target)
   Find the length of the smallest contiguous subarray whose sum >= target.
   Return 0 if no such subarray exists.

   Examples:
     smallest_subarray_with_sum([2, 1, 5, 2, 3, 2], 7) → 2
     smallest_subarray_with_sum([2, 1, 5, 2, 8], 7)    → 1
     smallest_subarray_with_sum([3, 4, 1, 1, 6], 8)    → 3
     smallest_subarray_with_sum([1, 1, 1], 10)          → 0

Hints:
  - Fixed window: maintain a sum, slide by adding right and removing left.
  - Variable window: expand right until condition met, then shrink left to
    find the minimum length.
"""


def max_sum_subarray(nums: list[int], k: int) -> int:
    if len(nums) < k:
        return 0
    window_sum = sum(nums[:k])
    best = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        best = max(best, window_sum)
    return best


def smallest_subarray_with_sum(nums: list[int], target: int) -> int:
    left = 0
    window_sum = 0
    min_len = float('inf')
    for right in range(len(nums)):
        window_sum += nums[right]
        while window_sum >= target:
            min_len = min(min_len, right - left + 1)
            window_sum -= nums[left]
            left += 1
    return 0 if min_len == float('inf') else min_len


def _run_tests():
    _cases = [
        (max_sum_subarray([2, 1, 5, 1, 3, 2], 3), 9, "max_sum_subarray([2,1,5,1,3,2], 3)"),
        (max_sum_subarray([2, 3, 4, 1, 5], 2), 7, "max_sum_subarray([2,3,4,1,5], 2)"),
        (max_sum_subarray([1], 2), 0, "max_sum_subarray([1], 2)"),
        (smallest_subarray_with_sum([2, 1, 5, 2, 3, 2], 7), 2, "smallest_subarray_with_sum([2,1,5,2,3,2], 7)"),
        (smallest_subarray_with_sum([2, 1, 5, 2, 8], 7), 1, "smallest_subarray_with_sum([2,1,5,2,8], 7)"),
        (smallest_subarray_with_sum([3, 4, 1, 1, 6], 8), 3, "smallest_subarray_with_sum([3,4,1,1,6], 8)"),
        (smallest_subarray_with_sum([1, 1, 1], 10), 0, "smallest_subarray_with_sum([1,1,1], 10)"),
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
