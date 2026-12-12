class Solution:
    def numSimilarGroups(self, strs):
        n = len(strs)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)

            if ra != rb:
                parent[ra] = rb

        def similar(a, b):
            diff = []

            for x, y in zip(a, b):
                if x != y:
                    diff.append((x, y))
                    if len(diff) > 2:
                        return False

            return len(diff) == 0 or (
                len(diff) == 2 and
                diff[0] == diff[1][::-1]
            )

        for i in range(n):
            for j in range(i + 1, n):
                if similar(strs[i], strs[j]):
                    union(i, j)

        return len({find(i) for i in range(n)})