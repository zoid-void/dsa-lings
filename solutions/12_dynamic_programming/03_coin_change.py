"""
Coin Change
============

You are given an integer array `coins` representing coins of different
denominations and an integer `amount` representing a total amount of money.

Return the fewest number of coins that you need to make up that amount.
If that amount of money cannot be made up by any combination of the coins,
return -1.

You may assume that you have an infinite number of each kind of coin.

Examples:
    >>> coin_change([1, 5, 10, 25], 30)
    2
    >>> coin_change([1, 2, 5], 11)
    3
    >>> coin_change([2], 3)
    -1
    >>> coin_change([1], 0)
    0

Hints:
- dp[i] = minimum coins to make amount i
- dp[0] = 0, dp[i] = min(dp[i - coin] + 1) for each coin
- Initialize dp with infinity (float('inf')), return -1 if dp[amount] is
  still infinity
"""


def coin_change(coins: list[int], amount: int) -> int:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1


def _run_tests():
    _cases = [
        (coin_change([1, 5, 10, 25], 30), 2, "coin_change([1,5,10,25], 30)"),
        (coin_change([1, 2, 5], 11), 3, "coin_change([1,2,5], 11)"),
        (coin_change([2], 3), -1, "coin_change([2], 3)"),
        (coin_change([1], 0), 0, "coin_change([1], 0)"),
        (coin_change([1], 1), 1, "coin_change([1], 1)"),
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
