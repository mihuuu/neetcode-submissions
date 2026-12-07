class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        visited = set()
        res = False
        def dfs(i, row, col):
            nonlocal res
            if i == len(word):
                res = True
                return 
            if not (0 <= row < m and 0<= col < n):
                return
            if (row, col) in visited or board[row][col] != word[i]:
                return
            
            visited.add((row, col))
            dfs(i+1, row+1, col)
            dfs(i+1, row, col+1)
            dfs(i+1, row-1, col)
            dfs(i+1, row, col-1)
            visited.remove((row, col))
        
        for i in range(m):
            for j in range(n):
                dfs(0, i, j)
        
        return res