from collections import defaultdict, deque

class Solution:
    def distanceK(self, root, target, k):
        graph = defaultdict(list)

        def build(node, parent=None):
            if not node:
                return

            if parent:
                graph[node].append(parent)
                graph[parent].append(node)

            build(node.left, node)
            build(node.right, node)

        build(root)

        queue = deque([(target, 0)])
        visited = {target}

        while queue:
            node, distance = queue.popleft()

            if distance == k:
                return [current.val for current, _ in queue] + [node.val]

            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, distance + 1))

        return []