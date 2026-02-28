"""
Lowest Common Ancestor of a BST

Given a Binary Search Tree and two node values p and q, find the value of
their Lowest Common Ancestor (LCA).

The LCA is the deepest node that has both p and q as descendants (a node
can be a descendant of itself).

Example:
            6
           / \
          2   8
         / \ / \
        0  4 7  9
          / \
         3   5

  LCA(2, 8) → 6   (root is ancestor of both)
  LCA(2, 4) → 2   (2 is ancestor of itself and 4)
  LCA(3, 5) → 4   (4 is parent of both 3 and 5)

Hints:
  - Use the BST property: left < root < right
  - If both p and q are smaller than root, LCA is in the left subtree
  - If both are larger, LCA is in the right subtree
  - Otherwise, root is the LCA (the paths to p and q diverge here)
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


def lowest_common_ancestor(root, p, q):
    while root:
        if p < root.val and q < root.val:
            root = root.left
        elif p > root.val and q > root.val:
            root = root.right
        else:
            return root.val


def _run_tests():
    tree = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])

    _cases = [
        (lowest_common_ancestor(tree, 2, 8), 6, "LCA(2, 8) in BST"),
        (lowest_common_ancestor(tree, 2, 4), 2, "LCA(2, 4) — node is own ancestor"),
        (lowest_common_ancestor(tree, 3, 5), 4, "LCA(3, 5) — parent of both"),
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
