class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        image
        INIT_COLOR = image[sr][sc]
        ROWS, COLS = len(image), len(image[0])

        if INIT_COLOR == color:
            return image

        def dfs(r,c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or image[r][c] is not INIT_COLOR:
                return
            
            image[r][c] = color

            dfs(r-1, c) # Up
            dfs(r, c-1) # Left
            dfs(r+1, c) # Down
            dfs(r, c+1) # Right

            return




        dfs(sr, sc)

        return image