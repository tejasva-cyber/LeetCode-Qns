class Solution:
    def eventualSafeNodes(self, graph):
        n = len(graph)
        state = [0] * n
        result = []

        def dfs(node):
            if state[node] != 0:
                return state[node] == 2

            state[node] = 1

            for neighbor in graph[node]:
                if state[neighbor] == 1 or not dfs(neighbor):
                    return False

            state[node] = 2
            return True

        for node in range(n):
            if dfs(node):
                result.append(node)

        return result