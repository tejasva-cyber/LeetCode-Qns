class Solution:
    def loudAndRich(self, richer, quiet):
        n = len(quiet)
        graph = [[] for _ in range(n)]

        for a, b in richer:
            graph[b].append(a)

        answer = list(range(n))
        visited = [False] * n

        def dfs(node):
            if visited[node]:
                return answer[node]

            visited[node] = True

            for richer_person in graph[node]:
                candidate = dfs(richer_person)

                if quiet[candidate] < quiet[answer[node]]:
                    answer[node] = candidate

            return answer[node]

        for i in range(n):
            dfs(i)

        return answer