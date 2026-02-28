"""
Jump Game

Given an array of non-negative integers where each element represents the
maximum jump length from that position, determine if you can reach the last
index starting from the first index.

Examples:
    can_jump([2,3,1,1,4]) == True
    can_jump([3,2,1,0,4]) == False
    can_jump([0])          == True
    can_jump([2,0,0])      == True
    can_jump([1,1,1,0])    == True

Hints:
    - Track the farthest index you can reach.
    - At each position i, if i > farthest, you're stuck.
    - Update farthest = max(farthest, i + nums[i]).
"""


def can_jump(nums: list[int]) -> bool:
    farthest = 0
    for i in range(len(nums)):
        if i > farthest:
            return False
        farthest = max(farthest, i + nums[i])
    return True


def _run_tests():
    _cases = [
        (can_jump([2, 3, 1, 1, 4]), True, "can reach end == True"),
        (can_jump([3, 2, 1, 0, 4]), False, "stuck at zero == False"),
        (can_jump([0]), True, "single element == True"),
        (can_jump([2, 0, 0]), True, "jump over zeros == True"),
        (can_jump([1, 1, 1, 0]), True, "step by step == True"),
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
