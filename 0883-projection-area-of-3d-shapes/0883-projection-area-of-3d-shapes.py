class Solution:
    def projectionArea(self, grid):
        top = sum(value > 0 for row in grid for value in row)
        front = sum(max(row) for row in grid)
        side = sum(max(grid[r][c] for r in range(len(grid))) for c in range(len(grid[0])))

        return top + front + side