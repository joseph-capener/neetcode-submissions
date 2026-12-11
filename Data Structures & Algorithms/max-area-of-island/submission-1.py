class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # We will need to keep track of the squares we visit (hash)

        # If its land, and unvisited, then traverse the whole island in every possible direction, marking squares as visited as we go, and increasing the count

        # We only need to keep track of the max count, so something like ans = max(ans, count)
        # Water shouldnt need to be marked as visited, keep the hash simple O(k) where k is the number of land squares as opposed to O(m*n)

        # This is the recursive approach
        self.visited = set()
        ROWS, COLS = len(grid), len(grid[0])
        self.max_size = 0
        
        def dfs(r, c):
            if (r < 0 or c < 0) or (r >= ROWS or c >= COLS): # Edge O(1)
                return 0
            if (r, c) in self.visited: # Already visited O(1)
                return 0
            if grid[r][c] == 0: # Water O(1)
                return 0

            self.visited.add((r,c))
            count = 1

            count += dfs(r, c-1) # Left
            count += dfs(r-1, c) # Up
            count += dfs(r, c+1) # Right
            count += dfs(r+1, c) # Down

            return count

        for r in range(ROWS):
            for c in range(COLS):
                self.max_size = max(dfs(r, c), self.max_size)

        return self.max_size

            

