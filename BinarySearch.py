class Solution:
    def isValidBST(self, root):
        # I check each node and make sure its value is within the allowed range.
        # For the left child, the value must be smaller, and for the right child, it must be larger.
        # I keep updating the range as I move down the tree, and return False if any node breaks the rule.

        def check(node, low, high):
            if not node:
                return True

            if node.val <= low or node.val >= high:
                return False

            return (check(node.left, low, node.val) and
                    check(node.right, node.val, high))

        return check(root, float('-inf'), float('inf'))


# Time Complexity: O(n) - We visit each node once.
# Space Complexity: O(h) - Recursive call stack, where h is the height of the tree.