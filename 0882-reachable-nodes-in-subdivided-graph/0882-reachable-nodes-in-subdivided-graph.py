import heapq
from collections import defaultdict

class Solution:
    def reachableNodes(self, edges, maxMoves, n):
        graph = defaultdict(list)

        for u, v, cnt in edges:
            graph[u].append((v, cnt + 1))
            graph[v].append((u, cnt + 1))

        distances = [float('inf')] * n
        distances[0] = 0
        heap = [(0, 0)]

        while heap:
            distance, node = heapq.heappop(heap)

            if distance > distances[node]:
                continue

            for neighbor, cost in graph[node]:
                new_distance = distance + cost

                if new_distance < distances[neighbor] and new_distance <= maxMoves:
                    distances[neighbor] = new_distance
                    heapq.heappush(heap, (new_distance, neighbor))

        answer = sum(distance <= maxMoves for distance in distances)

        for u, v, cnt in edges:
            from_u = max(0, maxMoves - distances[u]) if distances[u] <= maxMoves else 0
            from_v = max(0, maxMoves - distances[v]) if distances[v] <= maxMoves else 0
            answer += min(cnt, from_u + from_v)

        return answer