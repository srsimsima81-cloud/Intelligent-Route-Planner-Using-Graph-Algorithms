import heapq
from collections import deque

class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, weight):

        self.graph.setdefault(u, []).append((v, weight))
        self.graph.setdefault(v, []).append((u, weight))

    def bfs(self, start):

        visited = set()
        queue = deque([start])
        result = []

        while queue:

            node = queue.popleft()

            if node not in visited:

                visited.add(node)
                result.append(node)

                for neighbor, _ in self.graph[node]:

                    if neighbor not in visited:
                        queue.append(neighbor)

        return result

    def dfs(self, start):

        visited = set()
        result = []

        def helper(node):

            visited.add(node)
            result.append(node)

            for neighbor, _ in self.graph[node]:

                if neighbor not in visited:
                    helper(neighbor)

        helper(start)

        return result

    def dijkstra(self, start, end):

        distances = {
            node: float('inf')
            for node in self.graph
        }

        distances[start] = 0

        parent = {}

        pq = [(0, start)]

        while pq:

            current_distance, current_node = heapq.heappop(pq)

            if current_distance > distances[current_node]:
                continue

            for neighbor, weight in self.graph[current_node]:

                distance = current_distance + weight

                if distance < distances[neighbor]:

                    distances[neighbor] = distance
                    parent[neighbor] = current_node

                    heapq.heappush(
                        pq,
                        (distance, neighbor)
                    )

        path = []
        current = end

        while current != start:

            path.append(current)
            current = parent[current]

        path.append(start)
        path.reverse()

        return path, distances[end]