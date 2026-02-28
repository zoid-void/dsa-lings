"""
Best Time to Buy and Sell Stock

You are given an array prices where prices[i] is the price of a stock on day i.
Find the maximum profit from buying on one day and selling on a later day.
Return 0 if no profit is possible.

Function: max_profit(prices: list[int]) -> int

Examples:
  max_profit([7, 1, 5, 3, 6, 4]) → 5   (buy at 1, sell at 6)
  max_profit([7, 6, 4, 3, 1])    → 0   (prices only decrease)
  max_profit([2, 4, 1])          → 2   (buy at 2, sell at 4)
  max_profit([1])                → 0   (only one day)

Hints:
  - Track the minimum price seen so far.
  - At each step, the potential profit is current price - min price.
  - This is a sliding window where left tracks the buy day.
"""


def max_profit(prices: list[int]) -> int:
    min_price = float('inf')
    best = 0
    for price in prices:
        min_price = min(min_price, price)
        best = max(best, price - min_price)
    return best


def _run_tests():
    _cases = [
        (max_profit([7, 1, 5, 3, 6, 4]), 5, "max_profit([7,1,5,3,6,4])"),
        (max_profit([7, 6, 4, 3, 1]), 0, "max_profit([7,6,4,3,1])"),
        (max_profit([2, 4, 1]), 2, "max_profit([2,4,1])"),
        (max_profit([1]), 0, "max_profit([1])"),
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
