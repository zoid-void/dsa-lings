"""
Subsets (Power Set)
===================

Given an integer array of unique elements, return all possible subsets
(the power set). The solution set must not contain duplicate subsets.
Return the subsets in any order.

Examples:
    >>> sorted([sorted(s) for s in subsets([1, 2, 3])])
    [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    >>> sorted([sorted(s) for s in subsets([0])])
    [[], [0]]
    >>> subsets([])
    [[]]

Hints:
- For each element, decide to include it or not
- Build subsets incrementally: start with [], for each num, add it to all
  existing subsets
- Or use backtracking: at index i, include nums[i] and recurse, then
  exclude and recurse
"""


def subsets(nums: list[int]) -> list[list[int]]:
    result = []

    def backtrack(start, current):
        result.append(current[:])
        for i in range(start, len(nums)):
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()

    backtrack(0, [])
    return result


def _run_tests():
    _cases = [
        (sorted([sorted(s) for s in subsets([1, 2, 3])]),
         sorted([sorted(s) for s in [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]]),
         "subsets([1,2,3])"),
        (sorted([sorted(s) for s in subsets([0])]),
         [[], [0]],
         "subsets([0])"),
        (subsets([]),
         [[]],
         "subsets([])"),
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
