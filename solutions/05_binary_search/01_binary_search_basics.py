"""
Binary Search Basics — Warmup

Exercise 1: binary_search(nums, target)
    Given a sorted array of integers and a target value, return the index of
    the target if found, or -1 if not found.

    Examples:
        binary_search([-1,0,3,5,9,12], 9)  == 4
        binary_search([-1,0,3,5,9,12], 2)  == -1
        binary_search([5], 5)               == 0
        binary_search([], 1)                == -1

Exercise 2: search_insert_position(nums, target)
    Given a sorted array and a target, return the index where the target would
    be inserted to keep the array sorted. If the target is already present,
    return its index.

    Examples:
        search_insert_position([1,3,5,6], 5) == 2
        search_insert_position([1,3,5,6], 2) == 1
        search_insert_position([1,3,5,6], 7) == 4
        search_insert_position([1,3,5,6], 0) == 0

Hints:
    - Use left and right pointers, compute mid = (left + right) // 2.
    - Compare nums[mid] with target to decide which half to search.
    - For insert position, return left when the loop ends.
"""


def binary_search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def search_insert_position(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return left


def _run_tests():
    _cases = [
        (binary_search([-1, 0, 3, 5, 9, 12], 9), 4, "binary_search finds 9 at index 4"),
        (binary_search([-1, 0, 3, 5, 9, 12], 2), -1, "binary_search returns -1 for missing 2"),
        (binary_search([5], 5), 0, "binary_search single element found"),
        (binary_search([], 1), -1, "binary_search empty array"),
        (search_insert_position([1, 3, 5, 6], 5), 2, "insert position of 5 is 2"),
        (search_insert_position([1, 3, 5, 6], 2), 1, "insert position of 2 is 1"),
        (search_insert_position([1, 3, 5, 6], 7), 4, "insert position of 7 is 4"),
        (search_insert_position([1, 3, 5, 6], 0), 0, "insert position of 0 is 0"),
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
