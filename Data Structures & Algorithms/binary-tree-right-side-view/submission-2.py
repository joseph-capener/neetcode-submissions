# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque, defaultdict
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        #We could do DFS, and record only the right side nodes, maybe start with all node approach and just remove the left nodes from the logic?
        # No its more complicated than that. We would need to use a dictionary that maps the right most node to level (level key, node val).
        self.rightMostDict = defaultdict(int)

        def dfs(node: Optional[TreeNode], level): #Preorder reverse traversal
            if not node:
                return

            if level not in self.rightMostDict:
                self.rightMostDict[level] = node.val

            dfs(node.right,level+1)
            dfs(node.left,level+1)

            return
        

        dfs(root,0)
        return list(self.rightMostDict.values())