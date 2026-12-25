class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])

        o_nodes = set()
        border_nodes = set()

        for i in range(m):
            for j in range(n):
                if board[i][j] == "O":
                    o_nodes.add((i, j))
                    if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                        border_nodes.add((i, j))

        def dfs(root):
            stk = [root]
            while stk:
                i, j = stk.pop()
                for neighbor in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
                    if neighbor in o_nodes:
                        o_nodes.remove(neighbor)
                        stk.append(neighbor)
                    if neighbor in border_nodes:
                        border_nodes.remove(neighbor)

        while border_nodes:
            node = border_nodes.pop()
            o_nodes.remove(node)
            dfs(node)
        
        for node in o_nodes:
            i,j=node
            board[i][j]='X'