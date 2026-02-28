"""
Clone Graph
============

Given a reference of a node in a connected undirected graph, return a deep
copy (clone) of the graph. Each node contains a value and a list of its
neighbors.

    class Node:
        def __init__(self, val=0, neighbors=None):
            self.val = val
            self.neighbors = neighbors if neighbors is not None else []

The graph is represented by an adjacency list. The test cases build a graph,
clone it, and verify the clone has the same structure but different objects.

Examples:
    Input:  1 -- 2
            |    |
            4 -- 3
    Output: Deep copy of the same graph

    clone_graph(None) → None
    clone_graph(Node(1)) → new Node(1) with empty neighbors

Hints:
- Use BFS or DFS with a hash map: {original_node: cloned_node}
- When visiting a node, create its clone and recursively clone its neighbors
- The hash map prevents infinite loops on cycles
"""


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph(node: 'Node') -> 'Node':
    if node is None:
        return None
    cloned = {}
    from collections import deque
    queue = deque([node])
    cloned[node] = Node(node.val)
    while queue:
        cur = queue.popleft()
        for neighbor in cur.neighbors:
            if neighbor not in cloned:
                cloned[neighbor] = Node(neighbor.val)
                queue.append(neighbor)
            cloned[cur].neighbors.append(cloned[neighbor])
    return cloned[node]


def _run_tests():
    _pass = _fail = 0

    # Test 1: None input
    _desc = "clone_graph(None) is None"
    if clone_graph(None) is None:
        _pass += 1
    else:
        _fail += 1
        print(f"  FAIL: {_desc}")

    # Test 2: Single node
    _desc = "clone single node"
    _n1 = Node(1)
    _c1 = clone_graph(_n1)
    if _c1 is not None and _c1.val == 1 and _c1.neighbors == [] and _c1 is not _n1:
        _pass += 1
    else:
        _fail += 1
        print(f"  FAIL: {_desc}")

    # Test 3: Square graph 1--2, 2--3, 3--4, 4--1
    _desc = "clone square graph (1-2-3-4)"
    _n1 = Node(1)
    _n2 = Node(2)
    _n3 = Node(3)
    _n4 = Node(4)
    _n1.neighbors = [_n2, _n4]
    _n2.neighbors = [_n1, _n3]
    _n3.neighbors = [_n2, _n4]
    _n4.neighbors = [_n3, _n1]

    _clone = clone_graph(_n1)

    # Collect all cloned nodes via BFS
    _visited = {}
    _queue = [_clone]
    while _queue:
        _cur = _queue.pop(0)
        if _cur.val in _visited:
            continue
        _visited[_cur.val] = _cur
        for _nb in _cur.neighbors:
            if _nb.val not in _visited:
                _queue.append(_nb)

    _originals = {1: _n1, 2: _n2, 3: _n3, 4: _n4}
    _ok = True
    # Check all 4 nodes exist in clone
    if set(_visited.keys()) != {1, 2, 3, 4}:
        _ok = False
    else:
        for _v in [1, 2, 3, 4]:
            # Different object identity
            if _visited[_v] is _originals[_v]:
                _ok = False
                break
            # Same neighbor values
            _orig_nb = sorted([_nb.val for _nb in _originals[_v].neighbors])
            _clone_nb = sorted([_nb.val for _nb in _visited[_v].neighbors])
            if _orig_nb != _clone_nb:
                _ok = False
                break
            # Neighbor objects should be cloned (not original)
            for _nb in _visited[_v].neighbors:
                if _nb in [_n1, _n2, _n3, _n4]:
                    _ok = False
                    break

    if _ok:
        _pass += 1
    else:
        _fail += 1
        print(f"  FAIL: {_desc}")

    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
