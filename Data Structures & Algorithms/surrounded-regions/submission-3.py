class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])

        border_nodes = set()

        for i in range(m):
            for j in range(n):
                is_border = i == 0 or i == m - 1 or j == 0 or j == n - 1
                if is_border and board[i][j] == "O":
                    border_nodes.add((i, j))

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
            stk = [root]
            while stk:
                i, j = stk.pop()
                board[i][j] = "S"

                for neighbor in get_neighbors((i, j)):
                    if neighbor in border_nodes:
                        border_nodes.remove(neighbor)
                    stk.append(neighbor)

        while border_nodes:
            dfs(border_nodes.pop())

        for i in range(m):
            for j in range(n):
                if board[i][j] == "O":
                    board[i][j] = "X"
                if board[i][j] == "S":
                    board[i][j] = "O"
