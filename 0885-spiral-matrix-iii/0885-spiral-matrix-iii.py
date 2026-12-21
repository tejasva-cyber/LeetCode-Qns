class Solution:
    def spiralMatrixIII(self, rows, cols, rStart, cStart):
        result = [(rStart, cStart)]
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        steps = 1
        r, c = rStart, cStart
        direction = 0

        while len(result) < rows * cols:
            for _ in range(2):
                dr, dc = directions[direction]

                for _ in range(steps):
                    r += dr
                    c += dc

                    if 0 <= r < rows and 0 <= c < cols:
                        result.append([r, c])

                direction = (direction + 1) % 4

            steps += 1

        return result