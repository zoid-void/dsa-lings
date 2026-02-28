"""
Longest Substring Without Repeating Characters

Given a string s, find the length of the longest substring without repeating
characters.

Function: length_of_longest_substring(s: str) -> int

Examples:
  length_of_longest_substring("abcabcbb") → 3   ("abc")
  length_of_longest_substring("bbbbb")    → 1   ("b")
  length_of_longest_substring("pwwkew")   → 3   ("wke")
  length_of_longest_substring("")         → 0
  length_of_longest_substring("au")       → 2   ("au")

Hints:
  - Use a sliding window with a set to track characters in the current window.
  - When you find a duplicate, shrink from the left until the duplicate is removed.
  - Track the maximum window size seen.
"""


def length_of_longest_substring(s: str) -> int:
    char_set = set()
    left = 0
    best = 0
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        best = max(best, right - left + 1)
    return best


def _run_tests():
    _cases = [
        (length_of_longest_substring("abcabcbb"), 3, 'length_of_longest_substring("abcabcbb")'),
        (length_of_longest_substring("bbbbb"), 1, 'length_of_longest_substring("bbbbb")'),
        (length_of_longest_substring("pwwkew"), 3, 'length_of_longest_substring("pwwkew")'),
        (length_of_longest_substring(""), 0, 'length_of_longest_substring("")'),
        (length_of_longest_substring("au"), 2, 'length_of_longest_substring("au")'),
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
