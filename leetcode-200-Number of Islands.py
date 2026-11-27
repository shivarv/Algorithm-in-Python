class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        numberOfIslands = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1":
                    self.dps(grid, i, j)
                    numberOfIslands += 1
        return numberOfIslands

    def dps(self, grid: List[List[str]], r, c) -> None:
        if (r < 0 or r >= len(grid)) or (c < 0 or c >= len(grid[r])):
            return
        if grid[r][c] == "0":
            return
        grid[r][c] = "0"
        self.dps(grid, r + 1, c)
        self.dps(grid, r - 1, c)
        self.dps(grid, r, c + 1)
        self.dps(grid, r, c - 1)