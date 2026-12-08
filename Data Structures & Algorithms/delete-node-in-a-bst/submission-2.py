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
                curr = root.right
                while curr.left:
                    curr = curr.left
                
                root.val = curr.val
                root.right = self.deleteNode(root.right, curr.val)
                
        return root
            