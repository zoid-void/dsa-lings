"""
Stack Basics — Warmup

Exercise 1: is_balanced(s)
    Given a string of brackets ()[]{}. Return True if balanced.

    Examples:
        is_balanced("()[]{}") == True
        is_balanced("(]")     == False
        is_balanced("([)]")   == False
        is_balanced("{[]}")   == True
        is_balanced("")       == True

Exercise 2: reverse_string_stack(s)
    Reverse a string using a stack (list used as stack with append/pop).

    Examples:
        reverse_string_stack("hello") == "olleh"
        reverse_string_stack("")      == ""
        reverse_string_stack("a")     == "a"

Hints:
    - Push opening brackets onto the stack, pop and check when a closing
      bracket is found.
    - Use a dict to map closing brackets to their opening counterparts.
    - For reverse: push all chars onto the stack, then pop them all off.
"""


def is_balanced(s: str) -> bool:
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


def reverse_string_stack(s: str) -> str:
    stack = []
    for ch in s:
        stack.append(ch)
    result = []
    while stack:
        result.append(stack.pop())
    return ''.join(result)


def _run_tests():
    _cases = [
        (is_balanced("()[]{}"), True, "is_balanced('()[]{}')"),
        (is_balanced("(]"), False, "is_balanced('(]')"),
        (is_balanced("([)]"), False, "is_balanced('([)]')"),
        (is_balanced("{[]}"), True, "is_balanced('{[]}')"),
        (is_balanced(""), True, "is_balanced('')"),
        (reverse_string_stack("hello"), "olleh", "reverse_string_stack('hello')"),
        (reverse_string_stack(""), "", "reverse_string_stack('')"),
        (reverse_string_stack("a"), "a", "reverse_string_stack('a')"),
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
