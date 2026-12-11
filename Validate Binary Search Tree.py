#Problem 1

# For each node: If node.val is not strictly between (left, right), return false.
# Recursively:
# Validate the left subtree with updated range (left, node.val).
# Validate the right subtree with updated range (node.val, right).
# If all nodes satisfy their ranges then it is a valid BST.


#T: O(n)
#S: O(h) Where n is the number of nodes and h is the height of the given tree.


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def valid(root, left, right):
            if not root:
                return True

            if not (left < root.val < right):
                return False

            return valid(root.left, left, root.val) and valid(root.right, root.val, right)

        return valid(root, float('-inf'), float('inf'))