"""
Climbing Stairs
================

You are climbing a staircase. It takes n steps to reach the top. Each time
you can either climb 1 or 2 steps. In how many distinct ways can you climb
to the top?

Examples:
    >>> climb_stairs(1)
    1
    >>> climb_stairs(2)
    2
    >>> climb_stairs(3)
    3
    >>> climb_stairs(5)
    8

Hints:
- This is exactly Fibonacci! ways(n) = ways(n-1) + ways(n-2)
- Base cases: ways(1) = 1, ways(2) = 2
- Use tabulation for O(n) time, O(1) space
"""


def climb_stairs(n: int) -> int:
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


def _run_tests():
    _cases = [
        (climb_stairs(1), 1, "climb_stairs(1)"),
        (climb_stairs(2), 2, "climb_stairs(2)"),
        (climb_stairs(3), 3, "climb_stairs(3)"),
        (climb_stairs(5), 8, "climb_stairs(5)"),
        (climb_stairs(10), 89, "climb_stairs(10)"),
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
