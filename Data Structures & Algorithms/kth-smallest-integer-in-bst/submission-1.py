# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # I can do an inorder traversal DFS
        # Then I just decrement k till zero
        # When to decrement?
        self.ans = None
        self.k = k
        # Base Case
        def dfs(node):
            if not node or self.ans is not None:
                return

            # Left Traversal
            dfs(node.left)
            # In Order
            if self.ans is not None:
                return
            self.k -= 1
            if self.k == 0:
                self.ans = node.val
                return
            # Right Traversal
            dfs(node.right)

            return

        dfs(root)
        return self.ans
        