"""
Valid Parentheses

Given a string s containing just the characters '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.

An input string is valid if:
    1. Open brackets must be closed by the same type of bracket.
    2. Open brackets must be closed in the correct order.
    3. Every close bracket has a corresponding open bracket of the same type.

Examples:
    is_valid("()")     == True
    is_valid("()[]{}")  == True
    is_valid("(]")     == False
    is_valid("([)]")   == False
    is_valid("{[]}")   == True
    is_valid("")       == True
    is_valid("(")      == False
    is_valid("]")      == False

Hints:
    - Use a stack (Python list).
    - Map each closing bracket to its opening bracket.
    - For each char: if opening, push; if closing, check stack top matches.
"""


def is_valid(s: str) -> bool:
    stack = []
    mapping = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in mapping:
            if not stack or stack[-1] != mapping[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return len(stack) == 0


def _run_tests():
    _cases = [
        (is_valid("()"), True, "is_valid('()')"),
        (is_valid("()[]{}"), True, "is_valid('()[]{}')"),
        (is_valid("(]"), False, "is_valid('(]')"),
        (is_valid("([)]"), False, "is_valid('([)]')"),
        (is_valid("{[]}"), True, "is_valid('{[]}')"),
        (is_valid(""), True, "is_valid('')"),
        (is_valid("("), False, "is_valid('(')"),
        (is_valid("]"), False, "is_valid(']')"),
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
