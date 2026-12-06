class Solution:
    def buildTree(self, preorder, inorder):
        # I use the first element in preorder as the root of the tree.
        # I find that value in inorder to separate the left and right subtrees.
        # I repeat the same process recursively until the entire tree is built.

        inorder_map = {value: i for i, value in enumerate(inorder)}
        preorder_index = 0

        def build(left, right):
            nonlocal preorder_index

            if left > right:
                return None

            root_value = preorder[preorder_index]
            preorder_index += 1

            root = TreeNode(root_value)

            mid = inorder_map[root_value]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)


# Time Complexity: O(n) - Each node is created once, and dictionary lookups take O(1) on average.
# Space Complexity: O(n) - Dictionary storage and recursive call stack.



class Solution:
    def buildTree(self, preorder, inorder):
        # I create the root using the first value in preorder.
        # I use a stack to keep track of nodes and compare them with the inorder traversal.
        # When a node matches the current inorder value, I pop it and move to the next position to build the right subtree.

        if not preorder:
            return None

        root = TreeNode(preorder[0])
        stack = [root]
        inorder_index = 0

        for value in preorder[1:]:
            node = stack[-1]
            new_node = TreeNode(value)

            if node.val != inorder[inorder_index]:
                node.left = new_node
            else:
                while stack and stack[-1].val == inorder[inorder_index]:
                    node = stack.pop()
                    inorder_index += 1

                node.right = new_node

            stack.append(new_node)

        return root


# Time Complexity: O(n) - Each node is pushed and popped from the stack at most once.
# Space Complexity: O(n) - The stack can hold up to n nodes.