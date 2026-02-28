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
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
            return
        grid[r][c] = '0'
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                dfs(r, c)
    return count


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
