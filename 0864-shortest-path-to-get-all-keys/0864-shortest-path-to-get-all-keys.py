from collections import deque

class Solution:
    def shortestPathAllKeys(self, grid):
        m, n = len(grid), len(grid[0])
        start = None
        keys = 0

        for r in range(m):
            for c in range(n):
                if grid[r][c] == '@':
                    start = (r, c)
                elif grid[r][c].islower():
                    keys |= 1 << (ord(grid[r][c]) - ord('a'))

        queue = deque([(start[0], start[1], 0, 0)])
        visited = {(start[0], start[1], 0)}
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue:
            r, c, mask, steps = queue.popleft()

            if mask == keys:
                return steps

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < m and 0 <= nc < n):
                    continue

                char = grid[nr][nc]

                if char == '#':
                    continue

                if char.isupper() and not (mask & (1 << (ord(char.lower()) - ord('a')))):
                    continue

                new_mask = mask

                if char.islower():
                    new_mask |= 1 << (ord(char) - ord('a'))

                state = (nr, nc, new_mask)

                if state not in visited:
                    visited.add(state)
                    queue.append((nr, nc, new_mask, steps + 1))

        return -1