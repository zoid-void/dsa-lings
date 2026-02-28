"""
Valid Palindrome

A phrase is a palindrome if, after converting to lowercase and removing
non-alphanumeric characters, it reads the same forward and backward.

Function: is_palindrome(s: str) -> bool

Examples:
  is_palindrome("A man, a plan, a canal: Panama") → True
  is_palindrome("race a car")                     → False
  is_palindrome(" ")                               → True
  is_palindrome("ab_a")                            → True

Hints:
  - Use two pointers from both ends.
  - Skip non-alphanumeric characters with str.isalnum().
  - Compare characters case-insensitively with str.lower().
"""


def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


def _run_tests():
    _cases = [
        (is_palindrome("A man, a plan, a canal: Panama"), True, 'is_palindrome("A man, a plan, a canal: Panama")'),
        (is_palindrome("race a car"), False, 'is_palindrome("race a car")'),
        (is_palindrome(" "), True, 'is_palindrome(" ")'),
        (is_palindrome("ab_a"), True, 'is_palindrome("ab_a")'),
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
