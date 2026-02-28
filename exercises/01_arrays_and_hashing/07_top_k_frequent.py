"""
Top K Frequent Elements

Given an integer array nums and an integer k, return the k most frequent
elements. You may return the answer in any order.

Examples:
  >>> top_k_frequent([1, 1, 1, 2, 2, 3], 2)
  [1, 2]

  >>> top_k_frequent([1], 1)
  [1]

Hints:
  - Count frequencies with a dictionary first
  - You can sort by frequency, or use a bucket sort approach
  - Bucket sort: create buckets where index = frequency, then collect from highest
"""


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    # TODO: Implement
    pass


def _sort(result):
    return sorted(result) if result is not None else None


def _run_tests():
    _cases = [
        (_sort(top_k_frequent([1, 1, 1, 2, 2, 3], 2)), [1, 2], "top_k_frequent([1,1,1,2,2,3], 2)"),
        (_sort(top_k_frequent([1], 1)), [1], "top_k_frequent([1], 1)"),
        (_sort(top_k_frequent([4, 4, 4, 2, 2, 3, 3, 3], 2)), [3, 4], "top_k_frequent([4,4,4,2,2,3,3,3], 2)"),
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
