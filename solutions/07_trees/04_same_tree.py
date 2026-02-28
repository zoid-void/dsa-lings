"""
Same Tree

Given the roots of two binary trees p and q, check if they are structurally
identical and have the same node values.

Example 1:
    p:    1        q:    1
         / \            / \
        2   3          2   3
    → True

Example 2:
    p:    1        q:    1
         /              \
        2                2
    → False  (different structure)

Hints:
  - If both are None, they're the same
  - If one is None and the other isn't, they're different
  - Check that values match, then recurse on left and right subtrees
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


def is_same_tree(p, q):
    if p is None and q is None:
        return True
    if p is None or q is None:
        return False
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


def _run_tests():
    _cases = [
        (is_same_tree(build_tree([1, 2, 3]), build_tree([1, 2, 3])), True, "identical trees [1,2,3]"),
        (is_same_tree(build_tree([1, 2]), build_tree([1, None, 2])), False, "[1,2] vs [1,_,2]"),
        (is_same_tree(build_tree([1, 2, 1]), build_tree([1, 1, 2])), False, "[1,2,1] vs [1,1,2]"),
        (is_same_tree(None, None), True, "both empty"),
        (is_same_tree(build_tree([1]), None), False, "one empty, one not"),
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
