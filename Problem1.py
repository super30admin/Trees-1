# Time Complexity : O(n)
# Space Complexity : O(h)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use a prev pointer to store the last seen value.
#          2. If we do a DFS, the prev node is always the one with the lesser value than current root, if the tree is valid.
#          3. Check left subtree validity to fail fast and not recurse on the right subtree



# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        self.prev = None
        def dfs(node):
            if not node:
                return True

            if not dfs(node.left):
                return False
            
            if self.prev and self.prev.val >= node.val:
                return False

            self.prev = node
            
            return dfs(node.right)
            
        return dfs(root)