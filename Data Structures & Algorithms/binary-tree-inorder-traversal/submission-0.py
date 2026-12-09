# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans = []

        # Traverse Left Until leaf node, return val
        # Traverse Right Until leaf node, return val
        def dfs(root, ans) ->List[int]:
            if not root.left and not root.right:
                ans.append(root.val)
                return ans
            if root.left:
                ans = dfs(root.left,ans)
            ans.append(root.val)
            if root.right:
                ans = dfs(root.right,ans)
            return ans
            
        
                

        return dfs(root, ans) if root else ans