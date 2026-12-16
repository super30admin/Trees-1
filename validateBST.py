"""
Given the root of a binary tree, determine if it is a valid binary search tree (BST).

A valid BST is defined as follows:

The left subtree of a node contains only nodes with keys strictly less than the node's key.
The right subtree of a node contains only nodes with keys strictly greater than the node's key.
Both the left and right subtrees must also be binary search trees.

Time Complexity: O(n)
Space Complexity: O(logn)
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        self.prev = None
        self.flag = True
        def helper(root):
            if not root:
                return
            helper(root.left)
            if self.prev is not None and self.prev >= root.val: self.flag = False
            self.prev = root.val
            helper(root.right)
        helper(root)
        return self.flag
            