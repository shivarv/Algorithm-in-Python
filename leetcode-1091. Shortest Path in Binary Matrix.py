from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if not grid or grid[0][0] == 1:
            return -1
        return self.bfs(grid)
    def bfs(self, grid:list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        queueItem: deque[tuple[int, int, int]] = deque([(0, 0, 1)])
        grid[0][0] = 2
        directions = [(1, 1), (1, 0), (1, -1), 
                        (-1, 1), (-1, -1), (-1, 0),
                        (0, -1), (0, 1)
                        ]
        while queueItem:
            row, col,dist = queueItem.popleft()
            if row == rows - 1 and col == cols - 1:
                return dist
            for dr, dc in directions:
                if (row + dr >= 0 and row + dr < rows
                    and col + dc >= 0 and col + dc < cols
                    and grid[row][col] == 2 and grid[row + dr][col + dc] == 0):
                        grid[row + dr][col + dc] = 2
                        queueItem.append( (row + dr, col + dc, dist + 1))
        return -1


#better algo than the top
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if not grid or grid[0][0] == 1:
            return -1
        return self.bfs(grid)
    def bfs(self, grid:list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        count = 1
        queueItem: set[tuple[int, int]] = {(0, 0)}
        grid[0][0] = 2
        directions = [(1, 1), (1, 0), (1, -1), 
                        (-1, 1), (-1, -1), (-1, 0),
                        (0, -1), (0, 1)
                        ]
        
        while queueItem:
            currentQueue:set[tuple[int, int]] = set()
            while(queueItem):
                row, col = queueItem.pop()
                if row == rows - 1 and col == cols - 1:
                    return count
                for dr, dc in directions:
                    if (row + dr >= 0 and row + dr < rows
                        and col + dc >= 0 and col + dc < cols
                        and grid[row][col] == 2 and grid[row + dr][col + dc] == 0):
                            grid[row + dr][col + dc] = 2
                            currentQueue.add( (row + dr, col + dc))
            count += 1
            queueItem = currentQueue
        return -1
