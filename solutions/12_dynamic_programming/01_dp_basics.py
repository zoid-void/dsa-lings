"""
Dynamic Programming Basics
============================

Learn memoization (top-down) and tabulation (bottom-up) with classic problems.

Exercise 1: Fibonacci with Memoization
---------------------------------------
Return the nth Fibonacci number using top-down DP (memoization).
fib(0) = 0, fib(1) = 1, fib(n) = fib(n-1) + fib(n-2)

    >>> fib_memo(10)
    55

Exercise 2: Fibonacci with Tabulation
---------------------------------------
Return the nth Fibonacci number using bottom-up DP (tabulation).

    >>> fib_tab(10)
    55

Exercise 3: Count Paths
-------------------------
Count the number of unique paths in an m x n grid from top-left to
bottom-right, moving only right or down.

    >>> count_paths(3, 7)
    28

Hints:
- Memoization: use a dict or functools.lru_cache to cache results
- Tabulation: build array from bottom up, dp[i] = dp[i-1] + dp[i-2]
- Grid paths: dp[i][j] = dp[i-1][j] + dp[i][j-1]
"""


def fib_memo(n: int) -> int:
    memo = {}

    def helper(k):
        if k in memo:
            return memo[k]
        if k <= 1:
            return k
        memo[k] = helper(k - 1) + helper(k - 2)
        return memo[k]

    return helper(n)


def fib_tab(n: int) -> int:
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


def count_paths(m: int, n: int) -> int:
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    return dp[m - 1][n - 1]


def _run_tests():
    _cases = [
        (fib_memo(0), 0, "fib_memo(0)"),
        (fib_memo(1), 1, "fib_memo(1)"),
        (fib_memo(10), 55, "fib_memo(10)"),
        (fib_memo(30), 832040, "fib_memo(30)"),
        (fib_tab(0), 0, "fib_tab(0)"),
        (fib_tab(1), 1, "fib_tab(1)"),
        (fib_tab(10), 55, "fib_tab(10)"),
        (fib_tab(30), 832040, "fib_tab(30)"),
        (count_paths(3, 7), 28, "count_paths(3, 7)"),
        (count_paths(3, 2), 3, "count_paths(3, 2)"),
        (count_paths(1, 1), 1, "count_paths(1, 1)"),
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
