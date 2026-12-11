class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        self.image = image
        self.init_color = self.image[sr][sc]
        self.new_color = color
        ROWS, COLS = len(self.image), len(self.image[0])
        # self.visited = set() # Visited not necessary if the color is changed

        if self.init_color == self.new_color:
            return self.image

        def dfs(r,c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS:
                return
            if self.image[r][c] == self.init_color:
                self.image[r][c] = self.new_color
            else:
                return
            # self.visited.add((r,c))

            dfs(r-1, c) # Left
            dfs(r, c-1) # Up
            dfs(r+1, c) # Right
            dfs(r, c+1) # Down

            return




        dfs(sr, sc)

        return self.image