// Time Complexity : O(n), where n is the number of nodes in the tree
// Space Complexity : O(h), where h is the height of the tree (recursion stack)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// In a BST, every node has to fit inside a range set by the nodes above it, not just be compared with its parent.
// I use recursion and pass down a min and a max for each node.
// I start with Long.MIN_VALUE and Long.MAX_VALUE, so nodes holding the smallest or biggest int values still pass.
// When I go left, the current value becomes the new max, and when I go right, it becomes the new min.
// An empty node is valid, so I return true for it.
// I check the left subtree first, and then I return false if the current value is not strictly between min and max.
// Then I check the right subtree, and the tree is a valid BST only if both sides are true.
/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    boolean check;
    public boolean isValidBST(TreeNode root) {
        
        return recursive(root,Long.MIN_VALUE,Long.MAX_VALUE);
        
    }
    public boolean recursive(TreeNode root,long min,long max){
        if(root==null){
            return true;
        }
        boolean left=recursive(root.left,min,root.val);
        if(root.val>=max){
            return false;
        }
        if(root.val<=min){
            return false;
        }

        boolean right=recursive(root.right,root.val,max);
        return left&&right;

        
    }
}
