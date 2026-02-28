"""
Valid Anagram

Given two strings s and t, return True if t is an anagram of s, and False
otherwise. An anagram uses all the original letters exactly once.

Examples:
  >>> is_anagram("anagram", "nagaram")
  True

  >>> is_anagram("rat", "car")
  False

Hints:
  - Anagrams have the same character frequencies
  - Try counting characters with a dictionary
"""


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for ch in t:
        freq[ch] = freq.get(ch, 0) - 1
        if freq[ch] < 0:
            return False
    return True


def _run_tests():
    _cases = [
        (is_anagram("anagram", "nagaram"), True, "is_anagram('anagram', 'nagaram')"),
        (is_anagram("rat", "car"), False, "is_anagram('rat', 'car')"),
        (is_anagram("", ""), True, "is_anagram('', '')"),
        (is_anagram("a", "ab"), False, "is_anagram('a', 'ab')"),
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
