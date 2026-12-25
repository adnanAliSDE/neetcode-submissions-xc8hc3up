class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])

        
        def get_neighbors(cell):
            i, j = cell
            res = []
            if 0 <= i - 1 < m and board[i - 1][j] == "O":
                res.append((i - 1, j))
            if 0 <= i + 1 < m and board[i + 1][j] == "O":
                res.append((i + 1, j))
            if 0 <= j - 1 < n and board[i][j - 1] == "O":
                res.append((i, j - 1))
            if 0 <= j + 1 < n and board[i][j + 1] == "O":
                res.append((i, j + 1))

            return res

        def dfs(root):
            board[root[0]][root[1]]="S"
            stk = [root]
            while stk:
                cell = stk.pop()
                for i,j in get_neighbors(cell):
                    board[i][j] = "S"
                    stk.append((i,j))

        for i in range(m):
            for j in range(n):
                is_border = i == 0 or i == m - 1 or j == 0 or j == n - 1
                if is_border and board[i][j] == "O":
                    dfs((i,j))

        for i in range(m):
            for j in range(n):
                if board[i][j] == "O":
                    board[i][j] = "X"

                if board[i][j] == "S":
                    board[i][j] = "O"
