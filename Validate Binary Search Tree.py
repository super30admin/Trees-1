# Time Complexity : O(n)  #
# Space Complexity : o(h) 
# Did this code successfully run on Leetcode :Yes 

#Intution-
#we maintain flag True
#In inorder traversal, we maintain the value of the previous. For every node, we will compare if it is breaching or not. 
#If it breaches, we will set flag to false and conditional recursion helps exit early. 

class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        #self.array=[]
        self.prev=None
        self.flag=True
        self.helper(root)
        return self.flag 


    def helper(self,root:TreeNode):
        if root is None:
            return
        if not self.flag:       #Conditional
            return              #Recursion
        self.helper(root.left)
        if self.prev!=None and root.val<=self.prev.val:
            self.flag=False
        self.prev=root
        self.helper(root.right)


# Time Complexity : O(nlogn+n)  #sorting and visting all notes 
# Space Complexity : o(n+h) #for array and call stack
# Did this code successfully run on Leetcode :Yes 

#Intution-
#We'll perform inorder traversal and construct an array. 
#Since we are doing inorder, it will be sorted. 
#We will check whether the array is sorted or not using inbuilt, or we can do it by two pointers, 
#->checking the previous element of the whole array, which will reduce the time complexity to O(n). 

class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        self.array=[]
        self.helper(root)
        return len(self.array)==len(set(self.array)) and self.array==sorted(self.array) 


    def helper(self,root:TreeNode):
        if root is None:
            return
        self.helper(root.left)
        self.array.append(root.val)
        self.helper(root.right)
        