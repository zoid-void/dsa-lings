"""
Number of Islands
==================

Given an m x n 2D grid map of '1's (land) and '0's (water), count the number
of islands. An island is surrounded by water and is formed by connecting
adjacent lands horizontally or vertically. You may assume all four edges of
the grid are surrounded by water.

Examples:
    >>> num_islands([
    ...     ["1","1","1","1","0"],
    ...     ["1","1","0","1","0"],
    ...     ["1","1","0","0","0"],
    ...     ["0","0","0","0","0"]
    ... ])
    1
    >>> num_islands([
    ...     ["1","1","0","0","0"],
    ...     ["1","1","0","0","0"],
    ...     ["0","0","1","0","0"],
    ...     ["0","0","0","1","1"]
    ... ])
    3

Hints:
- Iterate through grid; when you find '1', increment count and flood-fill
  (DFS/BFS) to mark all connected land
- Mark visited cells by changing '1' to '0' (or use a visited set)
- Explore all 4 directions: up, down, left, right
"""


def num_islands(grid: list[list[str]]) -> int:
    # TODO: Implement
    pass


def _run_tests():
    _cases = [
        (num_islands([
            ["1", "1", "1", "1", "0"],
            ["1", "1", "0", "1", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "0", "0", "0"],
        ]), 1, "single island"),
        (num_islands([
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"],
        ]), 3, "three islands"),
        (num_islands([["0"]]), 0, "all water"),
        (num_islands([["1"]]), 1, "single cell island"),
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
