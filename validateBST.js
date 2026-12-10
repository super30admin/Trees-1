/**
 * Definition for a binary tree node.
 * function TreeNode(val, left, right) {
 *     this.val = (val===undefined ? 0 : val)
 *     this.left = (left===undefined ? null : left)
 *     this.right = (right===undefined ? null : right)
 * }
 */
/**
 * @param {TreeNode} root
 * @return {boolean}
 */
var isValidBST = function(root) {
    let flag = true;
    let prev = null;
    helper(root);
    return flag;
    function helper(root) {
        if(root === null ) {
            return;
        }

        helper(root.left);
        if(prev !== null && prev.val >= root.val) {
            flag  = false;
        }

        prev= root;
        helper(root.right);
    }
}



