# Time Complexity : O(n^2)  #creating 2n new arrays for n nodes
# Space Complexity : o(n^2) 
# Did this code successfully run on Leetcode :Yes 

#Intution
# 1. Slicing arrays based on partition, Inorder gives the Partion -> range of recursion can be identified
# Root- Preorder always gives root-> so build everytime from here

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        #base
        if not preorder or not inorder:
            return None
        root=TreeNode(preorder[0])
        idx=inorder.index(preorder[0])
        #Logic
        root.left=self.buildTree(preorder[1:idx+1],inorder[:idx])
        root.right=self.buildTree(preorder[idx+1:],inorder[idx+1:])
        return root

# Time Complexity : O(n)        #We will visit all nodes once. 
# Space Complexity : o(n+h)     #hash map, place, and call stack space 
# Did this code successfully run on Leetcode :Yes 

#Intution
# 1. Hashmap on Inorder array gives O(1) access to root index in 2nd array
#2. Construct the left subtree, then the right subtree. 

class Solution:
    def buildTree(self, preorder, inorder):
        self.idx = 0
        self.preorder= preorder
        self.inorder_map = {val: i for i, val in enumerate(inorder)}
        return self.helper( 0, len(inorder) - 1)

    def helper(self, start, end):
        if start > end:
            return

        root_val =  self.preorder[self.idx]
        self.idx += 1
        root = TreeNode(root_val)

        root_idx =  self.inorder_map[root_val]

        root.left = self.helper(start, root_idx - 1)
        root.right = self.helper(root_idx + 1, end)