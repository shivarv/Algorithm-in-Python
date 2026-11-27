from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rottenQueue = deque()
        freshCount  = 0
        rows = len(grid)
        cols = len(grid[0])
        directionOptions = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        minutes = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    freshCount += 1
                elif grid[i][j] == 2:
                    rottenQueue.append((i, j))
        if freshCount == 0:
            return minutes
        #queue gets empty when no value
        while freshCount > 0 and rottenQueue:
            # for orangeRow, orangeCol in rottenQueue: if loop keeps growin

            for _ in range(len(rottenQueue)):
                orangeRow, orangeCol = rottenQueue.popleft()
                for dr, dc in directionOptions:
                    if (
                        (orangeRow + dr >= 0 and orangeRow + dr < rows ) 
                        and (orangeCol + dc >= 0 and orangeCol + dc < cols )
                        ):
                        if grid[orangeRow + dr][orangeCol + dc] == 1:
                            freshCount -= 1
                            grid[orangeRow + dr][orangeCol + dc] = 2
                            rottenQueue.append((orangeRow + dr, orangeCol + dc))
            minutes += 1
        
        return minutes if freshCount == 0 else -1