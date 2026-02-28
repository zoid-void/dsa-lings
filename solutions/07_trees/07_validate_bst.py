"""
Validate Binary Search Tree

Given the root of a binary tree, determine if it is a valid BST.

A valid BST is defined as:
  - The left subtree of a node contains only nodes with values less than
    the node's value.
  - The right subtree contains only nodes with values greater than the
    node's value.
  - Both left and right subtrees must also be valid BSTs.

Example 1:        Example 2:
      2                  5
     / \                / \
    1   3              1   4    ← 4 < 5 but has children 3 and 6
  → True              / \
                     3   6
                   → False  (3 is in the right subtree of 5 but 3 < 5)

Hints:
  - Each node must be within a valid range (min_val, max_val)
  - Pass bounds down: left child must be < parent, right child must be > parent
  - Use float('-inf') and float('inf') as initial bounds
  - A helper function like is_valid(node, lo, hi) is useful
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


def is_valid_bst(root):
    def helper(node, lo, hi):
        if node is None:
            return True
        if node.val <= lo or node.val >= hi:
            return False
        return helper(node.left, lo, node.val) and helper(node.right, node.val, hi)

    return helper(root, float('-inf'), float('inf'))


def _run_tests():
    _cases = [
        (is_valid_bst(build_tree([2, 1, 3])), True, "valid BST [2,1,3]"),
        (is_valid_bst(build_tree([5, 1, 4, None, None, 3, 6])), False, "invalid [5,1,4,_,_,3,6]"),
        (is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7])), False, "invalid — 3 in right subtree of 5"),
        (is_valid_bst(None), True, "empty tree is valid"),
        (is_valid_bst(build_tree([1])), True, "single node is valid"),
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
