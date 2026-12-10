# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # DFS or BFS?
        # If BFS, we check each 0-indexed level and ensure the node count is equal to its level to the power of 2

        # Root: 2^0
        # Level 1: 2^1
        # Level 2: 2^2
        # etc...

        # When a level has less than 2^level nodes, it (or the next level) must be the last level


        # In DFS, we could do an inorder traversal to the leftmost leaf node, and that would give us a baseline, and anything greater or lower than that depth by 1 on any other leaf node would result in a false case. I think this approach would be faster in most every case. The worst case would be if its a very large tree with massive depth everywhere except the right most path, which would take the longest to get to and if that were much shorter than the rest it could have been solved faster with the BFS approach.
        
        def inOrder(node):
            if not node: # Leaf node
                return (True, 0)
            
            left_bal, left_h = inOrder(node.left)
            right_bal, right_h = inOrder(node.right)

            return (left_bal and right_bal and abs(left_h-right_h) <= 1, 1 + max(left_h, right_h))

        ans , _ = inOrder(root)
        return ans







