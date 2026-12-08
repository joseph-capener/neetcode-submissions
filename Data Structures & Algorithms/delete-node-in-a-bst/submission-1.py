# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # Case 1: Removed node has 0 or 1 children
        # Case 2: Removed node has 2 children (requires finding min node)
        if not root:
            return None
        

        if key < root.val:
            root.left = self.deleteNode(root.left,key) # Traverse left
        elif key > root.val:
            root.right = self.deleteNode(root.right,key)# Traverse right
        else:
            #Key found, begin remove
            if not root.right:
                return root.left
            elif not root.left:
                return root.right
            else: # Case 2
                minNode = self.FindMinNode(root.right)
                root.val = minNode.val
                root.right = self.deleteNode(root.right, minNode.val)
        return root

    def FindMinNode(self, root: Optional[TreeNode]):
            curr = root
            while curr and curr.left:
                curr = curr.left
            return curr