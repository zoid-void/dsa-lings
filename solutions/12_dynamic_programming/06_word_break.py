"""
Word Break
===========

Given a string `s` and a dictionary of strings `word_dict`, return True if
s can be segmented into a space-separated sequence of one or more dictionary
words.

Note that the same word in the dictionary may be reused multiple times in
the segmentation.

Examples:
    >>> word_break("leetcode", ["leet", "code"])
    True
    >>> word_break("applepenapple", ["apple", "pen"])
    True
    >>> word_break("catsandog", ["cats", "dog", "sand", "and", "cat"])
    False

Hints:
- dp[i] = True if s[:i] can be segmented
- dp[0] = True (empty string)
- dp[i] = True if any dp[j] is True AND s[j:i] is in word_dict
"""


def word_break(s: str, word_dict: list[str]) -> bool:
    word_set = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    return dp[len(s)]


def _run_tests():
    _cases = [
        (word_break("leetcode", ["leet", "code"]),
         True, 'word_break("leetcode", ["leet","code"])'),
        (word_break("applepenapple", ["apple", "pen"]),
         True, 'word_break("applepenapple", ["apple","pen"])'),
        (word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]),
         False, 'word_break("catsandog", ["cats","dog","sand","and","cat"])'),
        (word_break("a", ["a"]),
         True, 'word_break("a", ["a"])'),
        (word_break("ab", ["a"]),
         False, 'word_break("ab", ["a"])'),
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
