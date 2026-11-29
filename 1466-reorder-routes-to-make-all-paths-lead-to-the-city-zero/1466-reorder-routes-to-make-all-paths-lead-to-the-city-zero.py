class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        graph = [[] for _ in range(n)]

        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))

        visited = set()

        def dfs(node):
            visited.add(node)
            count = 0

            for neighbor, cost in graph[node]:
                if neighbor not in visited:
                    count += cost
                    count += dfs(neighbor)

            return count

        return dfs(0)

        