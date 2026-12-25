class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])

        o_nodes = set()
        for i in range(m):
            for j in range(n):
                if board[i][j] == "O":
                    o_nodes.add((i, j))

        def get_neighbors(cell):
            i, j = cell
            res = []
            if 0 <= i - 1 < m and board[i - 1][j] == "O":
                res.append((i - 1, j))
            if 0 <= i + 1 < m and board[i + 1][j] == "O":
                res.append((i + 1, j))

            if 0 <= j + 1 < n and board[i][j + 1] == "O":
                res.append((i, j + 1))

            if 0 <= j - 1 < n and board[i][j - 1] == "O":
                res.append((i, j - 1))
            return res

        def is_bordered(cell):
            i, j = cell
            if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                return True
            return False

        def dfs(root):
            stk = [root]
            region = []
            self.is_sorrounded = True
            while stk:
                v = stk.pop()
                region.append(v)
                if is_bordered(v):
                    self.is_sorrounded = False

                for neighbor in get_neighbors(v):
                    if neighbor in o_nodes:
                        stk.append(neighbor)
                        o_nodes.remove(neighbor)

            if self.is_sorrounded:
                for i, j in region:
                    board[i][j] = "X"

        while o_nodes:
            dfs(o_nodes.pop())
