"""
Trie Basics — Prefix Matching Warmup

Before building a full Trie, practice prefix-based operations on strings.

Implement:
  common_prefix(strs)           → Find the longest common prefix among a list
                                   of strings. Return "" if there is none.
  starts_with_filter(words, prefix) → Return all words that start with the
                                       given prefix.

Examples:
  common_prefix(["flower", "flow", "flight"]) → "fl"
  common_prefix(["dog", "racecar", "car"])    → ""
  starts_with_filter(["apple", "app", "apricot", "banana"], "app")
      → ["apple", "app"]

Hints:
  - Compare characters position by position across all strings
  - Stop at the shortest string's length or when characters differ
  - For starts_with_filter, use str.startswith()
"""


def common_prefix(strs):
    if not strs:
        return ""
    prefix = []
    for i in range(len(min(strs, key=len))):
        ch = strs[0][i]
        if all(s[i] == ch for s in strs):
            prefix.append(ch)
        else:
            break
    return "".join(prefix)


def starts_with_filter(words, prefix):
    return [w for w in words if w.startswith(prefix)]


def _run_tests():
    _cases = [
        (common_prefix(["flower", "flow", "flight"]), "fl", "common prefix: fl"),
        (common_prefix(["dog", "racecar", "car"]), "", "common prefix: none"),
        (common_prefix([""]), "", "common prefix: empty string"),
        (common_prefix(["alone"]), "alone", "common prefix: single word"),
        (
            starts_with_filter(["apple", "app", "apricot", "banana"], "app"),
            ["apple", "app"],
            "filter by 'app'",
        ),
        (
            starts_with_filter(["hello", "world"], "xyz"),
            [],
            "filter by 'xyz' — no matches",
        ),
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
