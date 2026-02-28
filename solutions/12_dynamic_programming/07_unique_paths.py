"""
Unique Paths
=============

A robot is located at the top-left corner of an m x n grid. The robot can
only move either down or right at any point in time. The robot is trying to
reach the bottom-right corner of the grid.

How many possible unique paths are there?

Examples:
    >>> unique_paths(3, 7)
    28
    >>> unique_paths(3, 2)
    3
    >>> unique_paths(1, 1)
    1

Hints:
- dp[i][j] = number of paths to reach cell (i, j)
- dp[i][j] = dp[i-1][j] + dp[i][j-1]
- First row and first column are all 1s (only one way to reach them)
- Can optimize space to a 1D array
"""


def unique_paths(m: int, n: int) -> int:
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    return dp[m - 1][n - 1]


def _run_tests():
    _cases = [
        (unique_paths(3, 7), 28, "unique_paths(3, 7)"),
        (unique_paths(3, 2), 3, "unique_paths(3, 2)"),
        (unique_paths(1, 1), 1, "unique_paths(1, 1)"),
        (unique_paths(7, 3), 28, "unique_paths(7, 3)"),
        (unique_paths(3, 3), 6, "unique_paths(3, 3)"),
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
