"""
Backtracking Basics
===================

Backtracking is a general algorithm for finding all (or some) solutions by
exploring candidates and abandoning ("backtracking") as soon as it determines
the candidate cannot lead to a valid solution.

Exercise 1: Permutations
-------------------------
Given a list of distinct integers, return all possible permutations.

    >>> sorted(permutations([1, 2, 3]))
    [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
    >>> permutations([1])
    [[1]]

Exercise 2: Generate Parentheses
---------------------------------
Given n pairs of parentheses, generate all combinations of well-formed
parentheses.

    >>> sorted(generate_parentheses(2))
    ['(())', '()()']
    >>> sorted(generate_parentheses(3))
    ['((()))', '(()())', '(())()', '()(())', '()()()']

Hints:
- Backtracking = make a choice, recurse, undo the choice
- For permutations: choose an unused element, add to current, recurse, remove
- For parentheses: track open and close counts, only add valid brackets
"""


def permutations(nums: list[int]) -> list[list[int]]:
    result = []
    used = set()

    def backtrack(current):
        if len(current) == len(nums):
            result.append(current[:])
            return
        for num in nums:
            if num not in used:
                used.add(num)
                current.append(num)
                backtrack(current)
                current.pop()
                used.remove(num)

    backtrack([])
    return result


def generate_parentheses(n: int) -> list[str]:
    result = []

    def backtrack(current, open_count, close_count):
        if len(current) == 2 * n:
            result.append("".join(current))
            return
        if open_count < n:
            current.append("(")
            backtrack(current, open_count + 1, close_count)
            current.pop()
        if close_count < open_count:
            current.append(")")
            backtrack(current, open_count, close_count + 1)
            current.pop()

    backtrack([], 0, 0)
    return result


def _run_tests():
    _cases = [
        (sorted(permutations([1, 2, 3])),
         sorted([[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
         "permutations([1,2,3])"),
        (sorted(permutations([1])),
         [[1]],
         "permutations([1])"),
        (sorted(generate_parentheses(1)),
         ["()"],
         "generate_parentheses(1)"),
        (sorted(generate_parentheses(2)),
         ["(())", "()()"],
         "generate_parentheses(2)"),
        (sorted(generate_parentheses(3)),
         ["((()))", "(()())", "(())()", "()(())", "()()()"],
         "generate_parentheses(3)"),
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
