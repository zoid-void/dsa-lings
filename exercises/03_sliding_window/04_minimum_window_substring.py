"""
Minimum Window Substring

Given strings s and t, find the minimum window substring of s that contains all
characters of t (including duplicates). Return "" if no such window exists.

Function: min_window(s: str, t: str) -> str

Examples:
  min_window("ADOBECODEBANC", "ABC") → "BANC"
  min_window("a", "a")              → "a"
  min_window("a", "aa")             → ""

Hints:
  - Use a frequency map for t to know what characters are needed.
  - Expand right to include characters, shrink left to minimize the window.
  - Track how many characters are "satisfied" to know when the window is valid.
"""


def min_window(s: str, t: str) -> str:
    # TODO: Implement
    pass


def _run_tests():
    _cases = [
        (min_window("ADOBECODEBANC", "ABC"), "BANC", 'min_window("ADOBECODEBANC", "ABC")'),
        (min_window("a", "a"), "a", 'min_window("a", "a")'),
        (min_window("a", "aa"), "", 'min_window("a", "aa")'),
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
