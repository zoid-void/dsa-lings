"""
Maximum Depth of Binary Tree

Given the root of a binary tree, return its maximum depth.

The maximum depth is the number of nodes along the longest path from the
root node down to the farthest leaf node.

Example:
        3
       / \
      9  20
         / \
        15   7

  max_depth → 3  (path: 3 → 20 → 15  or  3 → 20 → 7)

Hints:
  - Depth = 1 + max(depth of left, depth of right)
  - Base case: empty tree has depth 0
"""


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


def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def _run_tests():
    _cases = [
        (max_depth(build_tree([3, 9, 20, None, None, 15, 7])), 3, "depth of [3,9,20,_,_,15,7]"),
        (max_depth(build_tree([1, None, 2])), 2, "depth of [1,_,2]"),
        (max_depth(None), 0, "depth of empty tree"),
        (max_depth(build_tree([1])), 1, "depth of single node"),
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
