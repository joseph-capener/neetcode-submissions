class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        visited = set()
        ROWS, COLS = len(grid), len(grid[0])

        # O(n^2) necessary in order to check for all possible islands
        # I could modify grid by flipping 1s to 0s after fished visiting
        # Or we track visited coords in a set() O(m*n) extra space at the worst

        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r,c) in visited or grid[r][c] == "0":
                return
            visited.add((r,c))
            
            dfs(r, c-1) # Left
            dfs(r-1, c) # Up
            dfs(r, c+1) # Right
            dfs(r+1, c) # Down

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visited and grid[r][c] != "0":
                    count += 1
                    dfs(r,c)

        return count



