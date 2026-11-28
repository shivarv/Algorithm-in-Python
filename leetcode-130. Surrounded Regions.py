class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        itemQueue = set()
        for row in range(len(board)):
            if board[row][0] == 'O':
                board[row][0] = "#"
                # len(board[row]) - 1 is col end
                itemQueue.add((row, 0))
            if board[row][len(board[row]) - 1] == 'O':
                board[row][len(board[row]) - 1] = "#"
                itemQueue.add((row, len(board[row]) - 1))
        for col in range(len(board[0])):
            if board[0][col] == 'O':
                board[0][col] = '#'
                itemQueue.add((0, col))
            if board[len(board) - 1][col] == 'O':
                board[len(board) - 1][col] = '#'
                itemQueue.add((len(board) - 1, col))
        self.bfs(itemQueue, board)
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] =='#':
                    board[i][j] = 'O'
                elif board[i][j] =='O':
                    board[i][j] = 'X'
    def bfs(self, itemQueue: set[tuple[int, int]], board: list[list[str]]) -> None:
        traversalArray = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while itemQueue:
            row, col = itemQueue.pop()
            for dr,dc in traversalArray:
                if ((row + dr) >= 0 and (row + dr) < len(board) 
                and (col + dc) >= 0 and (col + dc) < len(board[row]) 
                and board[row][col] == '#' and board[row + dr][col + dc] == 'O'):
                    itemQueue.add((row + dr, col + dc))
                    board[row + dr][col + dc] = '#'
