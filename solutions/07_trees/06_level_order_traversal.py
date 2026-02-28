"""
Binary Tree Level Order Traversal

Given the root of a binary tree, return its level-order traversal as a list
of lists, where each inner list contains the values at that level.

Example:
        3
       / \
      9  20
         / \
        15   7

  level_order → [[3], [9, 20], [15, 7]]

Hints:
  - Use BFS with a queue (collections.deque)
  - Process all nodes at the current level before moving to the next
  - Track level size: for each level, pop exactly len(queue) nodes
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values):
    """Build a binary tree from level-order list (None for missing nodes)."""
    if not values:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def level_order(root):
    if not root:
        return []
    result = []
    q = deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        result.append(level)
    return result


def _run_tests():
    _cases = [
        (level_order(build_tree([3, 9, 20, None, None, 15, 7])), [[3], [9, 20], [15, 7]], "three levels"),
        (level_order(build_tree([1])), [[1]], "single node"),
        (level_order(None), [], "empty tree"),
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
