"""
Binary Tree Basics — Tree Traversals & Size

A binary tree is a data structure where each node has at most two children
(left and right). Traversals visit every node in a specific order:

  - Inorder:   left → root → right
  - Preorder:  root → left → right
  - Postorder: left → right → root

Implement:
  inorder(root)    → list of values in inorder
  preorder(root)   → list of values in preorder
  postorder(root)  → list of values in postorder
  tree_size(root)  → number of nodes in the tree

Example tree:
        4
       / \
      2   6
     / \ / \
    1  3 5  7

  inorder   → [1, 2, 3, 4, 5, 6, 7]
  preorder  → [4, 2, 1, 3, 6, 5, 7]
  postorder → [1, 3, 2, 5, 7, 6, 4]
  size      → 7

Hints:
  - Inorder: recurse left, visit node, recurse right
  - Preorder: visit node, recurse left, recurse right
  - Postorder: recurse left, recurse right, visit node
  - Base case: if root is None, return an empty list (or 0 for size)
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


def preorder(root):
    if root is None:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)


def postorder(root):
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]


def tree_size(root):
    if root is None:
        return 0
    return 1 + tree_size(root.left) + tree_size(root.right)


def _run_tests():
    tree = TreeNode(
        4,
        TreeNode(2, TreeNode(1), TreeNode(3)),
        TreeNode(6, TreeNode(5), TreeNode(7)),
    )

    _cases = [
        (inorder(tree), [1, 2, 3, 4, 5, 6, 7], "inorder of BST [1..7]"),
        (preorder(tree), [4, 2, 1, 3, 6, 5, 7], "preorder of BST [1..7]"),
        (postorder(tree), [1, 3, 2, 5, 7, 6, 4], "postorder of BST [1..7]"),
        (tree_size(tree), 7, "size of BST [1..7]"),
        (inorder(None), [], "inorder of empty tree"),
        (preorder(None), [], "preorder of empty tree"),
        (postorder(None), [], "postorder of empty tree"),
        (tree_size(None), 0, "size of empty tree"),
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
