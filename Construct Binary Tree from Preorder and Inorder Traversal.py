#Problem 2

# Create a root node with the first element of preorder.
# Find the index of the root value in inorder (call it mid).
# Recursively build the left subtree using preorder[1:mid+1] and inorder[0:mid].
# Recursively build the right subtree using preorder[mid+1:] and inorder[mid+1:].
# Return the root node.

#T: O(n^2)
#S: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder and not inorder:
            return None

        root = TreeNode(preorder[0])
        mid = inorder.index(preorder[0])

        root.left = self.buildTree(preorder[1:mid+1], inorder[:mid])
        root.right = self.buildTree(preorder[mid+1:], inorder[mid+1:])

        return root