"""
Invert Binary Tree

Given the root of a binary tree, invert it (mirror it) and return the root.

Every left child becomes the right child and vice versa, at every level.

Example:
    Input:        4               Output:       4
                 / \                           / \
                2   7                         7   2
               / \ / \                       / \ / \
              1  3 6  9                     9  6 3  1

  Level-order input:  [4, 2, 7, 1, 3, 6, 9]
  Level-order output: [4, 7, 2, 9, 6, 3, 1]

Hints:
  - Swap left and right children at each node
  - Recurse on both subtrees
  - Base case: if node is None, return None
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


def tree_to_list(root):
    """Convert tree to level-order list."""
    if not root:
        return []
    result = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    # Remove trailing Nones
    while result and result[-1] is None:
        result.pop()
    return result


def invert_tree(root):
    if root is None:
        return None
    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root


def _run_tests():
    _cases = [
        (
            tree_to_list(invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))),
            [4, 7, 2, 9, 6, 3, 1],
            "invert [4,2,7,1,3,6,9]",
        ),
        (
            tree_to_list(invert_tree(build_tree([2, 1, 3]))),
            [2, 3, 1],
            "invert [2,1,3]",
        ),
        (
            invert_tree(None),
            None,
            "invert empty tree",
        ),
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
