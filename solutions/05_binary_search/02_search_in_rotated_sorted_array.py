"""
Search in Rotated Sorted Array

A sorted array of distinct integers is rotated at some unknown pivot index.
Given the rotated array and a target value, return the index of the target
if found, or -1 if not found.

You must achieve O(log n) runtime complexity.

Examples:
    search([4,5,6,7,0,1,2], 0) == 4
    search([4,5,6,7,0,1,2], 3) == -1
    search([1], 0)              == -1
    search([1], 1)              == 0
    search([3,1], 1)            == 1

Hints:
    - One half of the array is always sorted.
    - Check if the target falls within the sorted half.
    - Use this to decide which half to search next.
"""


def search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1


def _run_tests():
    _cases = [
        (search([4, 5, 6, 7, 0, 1, 2], 0), 4, "search finds 0 at index 4"),
        (search([4, 5, 6, 7, 0, 1, 2], 3), -1, "search returns -1 for missing 3"),
        (search([1], 0), -1, "single element, target missing"),
        (search([1], 1), 0, "single element, target found"),
        (search([3, 1], 1), 1, "two elements, target at index 1"),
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
