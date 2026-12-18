"""
Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree.

Time complexity: O(n)
Space Complexity: O(n) + O(h)
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        self.idx = 0
        self.hashmap = {}
        for i in range(len(inorder)):
            self.hashmap[inorder[i]] = i
        def helper(preorder, st, en):
            if st > en: return None
            rootval = preorder[self.idx]
            self.idx += 1
            rootidx = self.hashmap.get(rootval)
            node = TreeNode(rootval)
            node.left = helper(preorder, st, rootidx - 1)
            node.right = helper(preorder, rootidx + 1, en)
            return node
        return helper(preorder, 0, len(preorder) - 1)