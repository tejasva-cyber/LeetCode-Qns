class Solution:
    def leafSimilar(self, root1, root2):
        def get_leaves(root):
            result = []
            stack = [root]

            while stack:
                node = stack.pop()

                if not node.left and not node.right:
                    result.append(node.val)
                else:
                    if node.right:
                        stack.append(node.right)
                    if node.left:
                        stack.append(node.left)

            return result

        return get_leaves(root1) == get_leaves(root2)