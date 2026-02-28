"""
Number of 1 Bits (Hamming Weight)

Write a function that takes a positive integer and returns the number of
set bits (1 bits) in its binary representation, also known as the Hamming
weight.

Examples:
    hamming_weight(11)         == 3    # 1011
    hamming_weight(128)        == 1    # 10000000
    hamming_weight(2147483645) == 30
    hamming_weight(0)          == 0
    hamming_weight(1)          == 1

Hints:
    - Use n & (n - 1) to clear the lowest set bit.
    - Count how many times you can do this before n becomes 0.
    - Alternative: check each bit with n & 1, then right-shift.
"""


def hamming_weight(n: int) -> int:
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def _run_tests():
    _cases = [
        (hamming_weight(11), 3, "hamming_weight(11) == 3"),
        (hamming_weight(128), 1, "hamming_weight(128) == 1"),
        (hamming_weight(2147483645), 30, "hamming_weight(2147483645) == 30"),
        (hamming_weight(0), 0, "hamming_weight(0) == 0"),
        (hamming_weight(1), 1, "hamming_weight(1) == 1"),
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
