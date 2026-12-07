class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        res = False
        # Optimize: to save space
        # no need to keep a separate set or matrix

        # (i, j) = current row, col
        # k = current index in word
        def dfs(i, j, k):
            nonlocal res
            # found
            if k == len(word):
                res = True
                return 
            # check boundary
            if not (0 <= i < m and 0<= j < n):
                return
            # match cuurent char => valid
            # exclude visited grids
            if board[i][j] != word[k]:
                return
            
            # mark current grid as used by setting to empty or '#'
            board[i][j] = ""
            dfs(i+1, j, k+1)
            dfs(i, j+1, k+1)
            dfs(i-1, j, k+1)
            dfs(i, j-1, k+1)
            board[i][j] = word[k]
        
        for i in range(m):
            for j in range(n):
                dfs(i, j, 0)
        
        return res