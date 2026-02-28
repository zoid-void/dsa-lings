"""
Graph Basics
=============

Learn graph representations and traversals.

Exercise 1: Build Adjacency List
---------------------------------
Given n nodes (0 to n-1) and a list of [u, v] undirected edges, return an
adjacency list as a dict {node: [neighbors]}.

    >>> build_adjacency_list(4, [[0,1],[0,2],[1,3]])
    {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}

Exercise 2: BFS
----------------
Return the BFS traversal order as a list. Visit neighbors in sorted order.

    >>> bfs({0:[1,2], 1:[0,3], 2:[0], 3:[1]}, 0)
    [0, 1, 2, 3]

Exercise 3: DFS
----------------
Return the DFS traversal order as a list. Visit neighbors in sorted order.

    >>> dfs({0:[1,2], 1:[0,3], 2:[0], 3:[1]}, 0)
    [0, 1, 3, 2]

Hints:
- Adjacency list: for each edge [u,v], add v to graph[u] and u to graph[v]
- BFS: use a queue (collections.deque), track visited set
- DFS: use recursion or a stack, track visited set
"""


def build_adjacency_list(n: int, edges: list[list[int]]) -> dict[int, list[int]]:
    # TODO: Implement
    pass


def bfs(graph: dict[int, list[int]], start: int) -> list[int]:
    # TODO: Implement
    pass


def dfs(graph: dict[int, list[int]], start: int) -> list[int]:
    # TODO: Implement
    pass


def _run_tests():
    _cases = [
        (build_adjacency_list(4, [[0, 1], [0, 2], [1, 3]]),
         {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]},
         "build_adjacency_list(4, [[0,1],[0,2],[1,3]])"),
        (bfs({0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}, 0),
         [0, 1, 2, 3],
         "bfs({0:[1,2], 1:[0,3], 2:[0], 3:[1]}, 0)"),
        (dfs({0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}, 0),
         [0, 1, 3, 2],
         "dfs({0:[1,2], 1:[0,3], 2:[0], 3:[1]}, 0)"),
        (bfs({0: []}, 0),
         [0],
         "bfs({0:[]}, 0)"),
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
