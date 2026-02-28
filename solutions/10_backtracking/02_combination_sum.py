"""
Combination Sum
===============

Given an array of distinct integers `candidates` and a target integer `target`,
return a list of all unique combinations of candidates where the chosen numbers
sum to target. The same number may be used an unlimited number of times.

The combinations may be returned in any order.

Examples:
    >>> sorted([sorted(c) for c in combination_sum([2, 3, 6, 7], 7)])
    [[2, 2, 3], [7]]
    >>> sorted([sorted(c) for c in combination_sum([2, 3, 5], 8)])
    [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    >>> combination_sum([2], 1)
    []

Hints:
- Sort candidates first to help avoid duplicates
- At each step, choose to include current candidate (can repeat) or skip to next
- Stop when target becomes 0 (found combination) or negative (invalid)
"""


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    candidates.sort()
    result = []

    def backtrack(start, current, remaining):
        if remaining == 0:
            result.append(current[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            current.append(candidates[i])
            backtrack(i, current, remaining - candidates[i])
            current.pop()

    backtrack(0, [], target)
    return result


def _run_tests():
    _cases = [
        (sorted([sorted(c) for c in combination_sum([2, 3, 6, 7], 7)]),
         [[2, 2, 3], [7]],
         "combination_sum([2,3,6,7], 7)"),
        (sorted([sorted(c) for c in combination_sum([2, 3, 5], 8)]),
         [[2, 2, 2, 2], [2, 3, 3], [3, 5]],
         "combination_sum([2,3,5], 8)"),
        (combination_sum([2], 1),
         [],
         "combination_sum([2], 1)"),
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
