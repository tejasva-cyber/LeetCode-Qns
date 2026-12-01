class Solution:
    def minDiffInBST(self, root):
        self.previous = None
        self.answer = float('inf')

        def inorder(node):
            if not node:
                return

            inorder(node.left)

            if self.previous is not None:
                self.answer = min(self.answer, node.val - self.previous)

            self.previous = node.val
            inorder(node.right)

        inorder(root)
        return self.answer