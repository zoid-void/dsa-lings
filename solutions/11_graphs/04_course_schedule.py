"""
Course Schedule
================

There are numCourses courses labeled from 0 to numCourses - 1. You are given
an array prerequisites where prerequisites[i] = [a, b] indicates that you
must take course b before course a.

Return True if you can finish all courses, or False otherwise.

Examples:
    >>> can_finish(2, [[1, 0]])
    True
    >>> can_finish(2, [[1, 0], [0, 1]])
    False

Hints:
- This is cycle detection in a directed graph
- Use topological sort (Kahn's algorithm with in-degrees) or DFS with coloring
- If a cycle exists, you can't finish all courses
"""


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    from collections import deque
    in_degree = [0] * num_courses
    graph = [[] for _ in range(num_courses)]
    for a, b in prerequisites:
        graph[b].append(a)
        in_degree[a] += 1
    queue = deque(i for i in range(num_courses) if in_degree[i] == 0)
    count = 0
    while queue:
        node = queue.popleft()
        count += 1
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    return count == num_courses


def _run_tests():
    _cases = [
        (can_finish(2, [[1, 0]]),
         True,
         "can_finish(2, [[1,0]])"),
        (can_finish(2, [[1, 0], [0, 1]]),
         False,
         "can_finish(2, [[1,0],[0,1]])"),
        (can_finish(5, [[1, 0], [2, 1], [3, 2], [4, 3]]),
         True,
         "can_finish(5, [[1,0],[2,1],[3,2],[4,3]])"),
        (can_finish(3, [[0, 1], [1, 2], [2, 0]]),
         False,
         "can_finish(3, [[0,1],[1,2],[2,0]])"),
        (can_finish(1, []),
         True,
         "can_finish(1, [])"),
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
