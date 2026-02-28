"""
Hash Map Basics — Warmup to learn dict/set operations.

Tasks:
  1. char_frequency(s)        → return dict mapping each char to its count
  2. first_unique_char(s)     → return index of first non-repeating char, or -1
  3. has_unique_elements(lst)  → return True if all elements are unique

Examples:
  >>> char_frequency("hello")
  {'h': 1, 'e': 1, 'l': 2, 'o': 1}

  >>> first_unique_char("leetcode")
  0

  >>> has_unique_elements([1, 2, 3])
  True

Hints:
  - Python's collections are useful, but try building frequency maps manually first
  - For first_unique_char, build frequency map then scan string again
  - Compare len(set(lst)) with len(lst) for uniqueness check
"""


def char_frequency(s: str) -> dict:
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


def first_unique_char(s: str) -> int:
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1


def has_unique_elements(lst: list) -> bool:
    return len(set(lst)) == len(lst)


def _run_tests():
    _cases = [
        (char_frequency("hello"), {'h': 1, 'e': 1, 'l': 2, 'o': 1}, "char_frequency('hello')"),
        (char_frequency(""), {}, "char_frequency('')"),
        (first_unique_char("leetcode"), 0, "first_unique_char('leetcode')"),
        (first_unique_char("aabb"), -1, "first_unique_char('aabb')"),
        (first_unique_char("aabbc"), 4, "first_unique_char('aabbc')"),
        (has_unique_elements([1, 2, 3]), True, "has_unique_elements([1,2,3])"),
        (has_unique_elements([1, 2, 2]), False, "has_unique_elements([1,2,2])"),
        (has_unique_elements([]), True, "has_unique_elements([])"),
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
