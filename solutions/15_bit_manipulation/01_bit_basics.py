"""
Bit Manipulation Basics — Learn bitwise operations.

1) get_bit(n, i) → Return the ith bit (0-indexed from right) of integer n.
2) set_bit(n, i) → Set the ith bit of n to 1 and return the result.
3) clear_bit(n, i) → Clear the ith bit of n (set to 0) and return the result.
4) count_set_bits(n) → Count the number of 1 bits in n.

Examples:
    get_bit(5, 0) == 1      # 5 = 101, bit 0 is 1
    get_bit(5, 1) == 0      # 5 = 101, bit 1 is 0
    get_bit(5, 2) == 1      # 5 = 101, bit 2 is 1
    set_bit(5, 1) == 7      # 101 → 111
    set_bit(5, 0) == 5      # already set
    clear_bit(5, 2) == 1    # 101 → 001
    clear_bit(5, 0) == 4    # 101 → 100
    count_set_bits(5) == 2
    count_set_bits(7) == 3
    count_set_bits(0) == 0

Hints:
    - get_bit: use (n >> i) & 1
    - set_bit: use n | (1 << i)
    - clear_bit: use n & ~(1 << i)
    - count_set_bits: use n & (n-1) trick to clear lowest set bit,
      or check each bit.
"""


def get_bit(n: int, i: int) -> int:
    return (n >> i) & 1


def set_bit(n: int, i: int) -> int:
    return n | (1 << i)


def clear_bit(n: int, i: int) -> int:
    return n & ~(1 << i)


def count_set_bits(n: int) -> int:
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def _run_tests():
    _cases = [
        (get_bit(5, 0), 1, "get_bit(5, 0) == 1"),
        (get_bit(5, 1), 0, "get_bit(5, 1) == 0"),
        (get_bit(5, 2), 1, "get_bit(5, 2) == 1"),
        (set_bit(5, 1), 7, "set_bit(5, 1) == 7"),
        (set_bit(5, 0), 5, "set_bit(5, 0) == 5"),
        (clear_bit(5, 2), 1, "clear_bit(5, 2) == 1"),
        (clear_bit(5, 0), 4, "clear_bit(5, 0) == 4"),
        (count_set_bits(5), 2, "count_set_bits(5) == 2"),
        (count_set_bits(7), 3, "count_set_bits(7) == 3"),
        (count_set_bits(0), 0, "count_set_bits(0) == 0"),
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
