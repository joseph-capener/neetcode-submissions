# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        #We could do DFS, and record only the right side nodes, maybe start with all node approach and just remove the left nodes from the logic?
        # No its more complicated than that. We would need to use a dictionary that maps the right most node to level (level key, node val).


        # With a BFS approach, we could go right to left for the queue, and the first element popped we add that val to the answer, but then the rest we just use to get the lower level nodes. More intutive than dfs for this problem

        def bfs(node: Optional[TreeNode]) -> List[int]:
            queue = deque()
            ans = []

            if node:
                queue.append(node)

            while queue:
                for i in range(len(queue)): # Make sure that len(queue) works
                    curr = queue.popleft()
                    if i == 0:
                        ans.append(curr.val)

                    if curr.right:
                        queue.append(curr.right)
                    
                    if curr.left:
                        queue.append(curr.left)

                    

            return ans

        return bfs(root)