// Time Complexity : O(n), where n is the number of nodes in the tree
// Space Complexity : O(n), for the map and the recursion stack
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// In preorder, the first value is always the root, and in inorder, the root splits the left subtree from the right one.
// I store every inorder value with its index in a map, so I can find the root's position in O(1).
// I use counter to point to the root in preorder, and left and right to mark my current range in inorder.
// If left crosses right, there are no nodes here, so I return null.
// The size of the left subtree is index - left.
// The left child's root is the very next value in preorder, which is counter + 1.
// The right child's root comes after the whole left subtree, which is counter + 1 + size.
// I build both sides recursively and return the root.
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
    Map<Integer,Integer> map;
    public TreeNode buildTree(int[] preorder, int[] inorder) {
        map=new HashMap<>();
        int left=0,right=inorder.length-1;
        for(int i=0;i<inorder.length;i++){
            map.put(inorder[i],i);
        }

        
        return recursive(preorder,inorder,0,left,right);
    }
    public TreeNode recursive(int[] preorder,int[] inorder,int counter,int left,int right){
        if(left>right || counter>=preorder.length){
            return null;
        }
        TreeNode root=new TreeNode(preorder[counter]);
        int index=map.get(root.val);
        int size=index-left;
        root.left=recursive(preorder,inorder,counter+1,left,index-1);
        root.right=recursive(preorder,inorder,counter+1+size,index+1,right);
        return root;
    }
}
