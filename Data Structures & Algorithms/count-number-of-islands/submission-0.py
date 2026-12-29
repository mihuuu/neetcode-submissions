class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        res = 0

        def dfs(i, j):
            # check bounds
            if i < 0 or i >= row or j < 0 or j >= col:
                return
            # only connect lands
            if grid[i][j] != "1":
                return
            # mark as visited
            grid[i][j] = "0"
            # explore 4 directions
            dfs(i, j+1)
            dfs(i, j-1)
            dfs(i+1, j)
            dfs(i-1, j)

        for i in range(row):
            for j in range(col):
                if grid[i][j] == "1":
                    dfs(i, j)
                    res += 1
        
        return res
