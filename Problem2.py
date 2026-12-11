# Time Complexity : O(m + n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. For each index in preorder, choose it as a root and look for the index of that element in the inorder array using a hashmap.
#          2. All the elements to the left the root index is the left subtree for the root and same for right using the inorder array.
#          3. Recurse using the start and end pointers to form the left and right subtree of each root node.



class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        self.idx = 0
        self.in_map = {val:i for i, val in enumerate(inorder)}
        def dfs(start, end):
            if start > end:
                return
            
            root_val = preorder[self.idx]
            self.idx += 1
            root_idx = self.in_map[root_val]
            

            root = TreeNode(root_val)
            root.left = dfs(start, root_idx - 1)
            root.right = dfs(root_idx + 1, end)

            return root
        
        return dfs(0, len(inorder) - 1)