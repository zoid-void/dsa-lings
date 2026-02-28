"""
Group Anagrams

Given an array of strings strs, group the anagrams together. You can return
the answer in any order. An anagram is a word formed by rearranging the
letters of another word, using all the original letters exactly once.

Examples:
  >>> group_anagrams(["eat","tea","tan","ate","nat","bat"])
  [["ate","eat","tea"],["bat"],["nat","tan"]]

  >>> group_anagrams([""])
  [[""]]

Hints:
  - Anagrams share the same sorted character sequence
  - Use sorted(word) as a dictionary key (convert to tuple)
  - defaultdict(list) is useful here
"""

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for word in strs:
        key = tuple(sorted(word))
        groups[key].append(word)
    return list(groups.values())


def _normalize(groups):
    """Sort each group and sort the list of groups for comparison."""
    if groups is None:
        return None
    return sorted(sorted(g) for g in groups)


def _run_tests():
    _cases = [
        (
            _normalize(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])),
            _normalize([["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]),
            "group_anagrams(['eat','tea','tan','ate','nat','bat'])",
        ),
        (
            _normalize(group_anagrams([""])),
            _normalize([[""]] ),
            "group_anagrams([''])",
        ),
        (
            _normalize(group_anagrams(["a"])),
            _normalize([["a"]]),
            "group_anagrams(['a'])",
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
