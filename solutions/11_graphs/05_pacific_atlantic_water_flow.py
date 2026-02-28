"""
Pacific Atlantic Water Flow
=============================

There is an m x n rectangular island that borders both the Pacific Ocean and
the Atlantic Ocean. The Pacific Ocean touches the island's left and top edges,
and the Atlantic Ocean touches the island's right and bottom edges.

Water can only flow in four directions (up, down, left, right) from a cell
to an adjacent cell with height less than or equal to the current cell's height.

Return a list of grid coordinates where water can flow to both the Pacific
and Atlantic oceans.

Examples:
    >>> sorted(pacific_atlantic([
    ...     [1,2,2,3,5],
    ...     [3,2,3,4,4],
    ...     [2,4,5,3,1],
    ...     [6,7,1,4,5],
    ...     [5,1,1,2,4]
    ... ]))
    [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]

    >>> pacific_atlantic([[1]])
    [[0, 0]]

Hints:
- Instead of flowing from each cell, start from ocean borders and flow UPHILL
- BFS/DFS from all Pacific border cells, then from all Atlantic border cells
- Cells reachable from both are in the answer
"""


def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    if not heights:
        return []
    from collections import deque
    rows, cols = len(heights), len(heights[0])

    def bfs(starts):
        reachable = set(starts)
        queue = deque(starts)
        while queue:
            r, c = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in reachable and heights[nr][nc] >= heights[r][c]:
                    reachable.add((nr, nc))
                    queue.append((nr, nc))
        return reachable

    pacific = [(r, 0) for r in range(rows)] + [(0, c) for c in range(1, cols)]
    atlantic = [(r, cols - 1) for r in range(rows)] + [(rows - 1, c) for c in range(cols - 1)]

    pacific_reach = bfs(pacific)
    atlantic_reach = bfs(atlantic)

    return sorted([r, c] for r, c in pacific_reach & atlantic_reach)


def _run_tests():
    _cases = [
        (sorted(pacific_atlantic([
            [1, 2, 2, 3, 5],
            [3, 2, 3, 4, 4],
            [2, 4, 5, 3, 1],
            [6, 7, 1, 4, 5],
            [5, 1, 1, 2, 4],
        ])),
         sorted([[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]),
         "5x5 grid"),
        (pacific_atlantic([[1]]),
         [[0, 0]],
         "single cell"),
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
