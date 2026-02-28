"""
Counting Bits

Given an integer n, return an array of length n+1 where ans[i] is the
number of 1's in the binary representation of i, for every i in [0, n].

Examples:
    counting_bits(2) == [0, 1, 1]
    counting_bits(5) == [0, 1, 1, 2, 1, 2]
    counting_bits(0) == [0]

Hints:
    - dp[i] = dp[i >> 1] + (i & 1)
    - Or: dp[i] = dp[i & (i-1)] + 1
    - The number of bits in i equals bits in i//2 plus the last bit.
"""


def counting_bits(n: int) -> list[int]:
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp


def _run_tests():
    _cases = [
        (counting_bits(2), [0, 1, 1], "counting_bits(2) == [0,1,1]"),
        (counting_bits(5), [0, 1, 1, 2, 1, 2], "counting_bits(5) == [0,1,1,2,1,2]"),
        (counting_bits(0), [0], "counting_bits(0) == [0]"),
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
