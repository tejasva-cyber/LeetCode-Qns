from collections import deque

class Solution:
    def shortestPathLength(self, graph):
        n = len(graph)
        target = (1 << n) - 1
        queue = deque((1 << i, i, 0) for i in range(n))
        visited = {(1 << i, i) for i in range(n)}

        while queue:
            mask, node, distance = queue.popleft()

            if mask == target:
                return distance

            for neighbor in graph[node]:
                new_mask = mask | (1 << neighbor)
                state = (new_mask, neighbor)

                if state not in visited:
                    visited.add(state)
                    queue.append((new_mask, neighbor, distance + 1))

        return 0