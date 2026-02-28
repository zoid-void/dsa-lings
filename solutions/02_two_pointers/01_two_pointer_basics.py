"""
Two Pointer Basics — Warmup

Learn the two-pointer technique with simple tasks on SORTED arrays.

1) pair_sum_sorted(nums, target)
   Given a SORTED array, find two numbers that add to target.
   Return their indices as [i, j]. Assume exactly one solution exists.

   Examples:
     pair_sum_sorted([1, 2, 3, 4, 6], 6) → [1, 3]
     pair_sum_sorted([2, 3, 5, 8], 13)   → [2, 3]

2) remove_duplicates(nums)
   Given a SORTED array, remove duplicates IN-PLACE and return the new length.
   Modify nums so the first k elements contain the unique values.

   Examples:
     remove_duplicates([1, 1, 2])                   → 2
     remove_duplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]) → 5

Hints:
  - Use left and right pointers starting at opposite ends for pair_sum.
  - If sum too small, move left pointer right; if too big, move right pointer left.
  - For remove_duplicates, use a slow pointer to track the write position.
"""


def pair_sum_sorted(nums: list[int], target: int) -> list[int]:
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1
        else:
            right -= 1


def remove_duplicates(nums: list[int]) -> int:
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


def _run_tests():
    _cases = [
        (pair_sum_sorted([1, 2, 3, 4, 6], 6), [1, 3], "pair_sum_sorted([1,2,3,4,6], 6)"),
        (pair_sum_sorted([2, 3, 5, 8], 13), [2, 3], "pair_sum_sorted([2,3,5,8], 13)"),
        (remove_duplicates([1, 1, 2]), 2, "remove_duplicates([1,1,2])"),
        (remove_duplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]), 5, "remove_duplicates([0,0,1,1,1,2,2,3,3,4])"),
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
