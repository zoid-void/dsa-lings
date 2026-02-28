"""
Greedy Basics — Learn greedy thinking.

1) min_coins_greedy(coins, amount)
   Given sorted coin denominations (descending) and an amount, return the
   minimum number of coins using the greedy approach (always pick the largest
   coin possible). Return -1 if the amount cannot be made exactly.

   Note: greedy doesn't always give the optimal answer for arbitrary coin
   sets, but works for standard denominations like [25, 10, 5, 1].

   Examples:
       min_coins_greedy([25, 10, 5, 1], 41) == 4   # 25+10+5+1
       min_coins_greedy([25, 10, 5, 1], 30) == 2   # 25+5
       min_coins_greedy([25, 10, 5, 1], 0)  == 0

2) activity_selection(activities)
   Given a list of [start, end] activities, return the maximum number of
   non-overlapping activities you can attend.

   Classic greedy: sort by end time, then greedily pick the earliest-ending
   activity that doesn't overlap with the last picked one.

   Examples:
       activity_selection([[1,3],[2,5],[3,6],[5,7],[8,9]]) == 3
       activity_selection([[1,2],[2,3],[3,4]])              == 3
       activity_selection([[1,10]])                         == 1

Hints:
    - Greedy = make the locally optimal choice at each step.
    - For coins: repeatedly subtract the largest coin that fits.
    - For activities: sort by end time, pick non-overlapping ones greedily.
"""


def min_coins_greedy(coins: list[int], amount: int) -> int:
    count = 0
    for coin in sorted(coins, reverse=True):
        count += amount // coin
        amount %= coin
    return count if amount == 0 else -1


def activity_selection(activities: list[list[int]]) -> int:
    activities.sort(key=lambda x: x[1])
    count = 0
    last_end = float('-inf')
    for start, end in activities:
        if start >= last_end:
            count += 1
            last_end = end
    return count


def _run_tests():
    _cases = [
        (min_coins_greedy([25, 10, 5, 1], 41), 4, "min_coins_greedy([25,10,5,1], 41) == 4"),
        (min_coins_greedy([25, 10, 5, 1], 30), 2, "min_coins_greedy([25,10,5,1], 30) == 2"),
        (min_coins_greedy([25, 10, 5, 1], 0), 0, "min_coins_greedy([25,10,5,1], 0) == 0"),
        (activity_selection([[1, 3], [2, 5], [3, 6], [5, 7], [8, 9]]), 3, "activity_selection 5 activities == 3"),
        (activity_selection([[1, 2], [2, 3], [3, 4]]), 3, "activity_selection consecutive == 3"),
        (activity_selection([[1, 10]]), 1, "activity_selection single == 1"),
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
