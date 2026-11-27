class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        maxIslandSize = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    maxIslandSize = max(maxIslandSize, self.dfsSize(grid, i, j))
        return maxIslandSize

    def dfsSize(self, grid: list[list[int]], r: int, c: int) -> int:
        if ((r < 0 or r >= len(grid)) or (c < 0 or c >= len(grid[r]))
        or grid[r][c] == 0):
            return 0
        grid[r][c] = 0
        return (1 + self.dfsSize(grid, r + 1, c)
                + self.dfsSize(grid, r - 1, c)
                + self.dfsSize(grid, r, c + 1)
                + self.dfsSize(grid, r, c - 1))
