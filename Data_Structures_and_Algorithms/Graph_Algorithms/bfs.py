
from collections import deque


def bfs(graph, start=None):
    visited = set()
    result = []

    def traverse(node):
        queue = deque([node])
        visited.add(node)

        while queue:
            current = queue.popleft()
            result.append(current)

            for neighbour in graph.get(current, []):
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)

    if start is not None:
        if start not in graph:
            raise ValueError("Starting node does not exist")

        traverse(start)

    # Handle disconnected components
    for node in graph:
        if node not in visited:
            traverse(node)

    return result


# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C'],
    'G': ['H'],
    'H': ['G'],
    'I': []
}


if __name__ == "__main__":
    print("BFS Traversal:", bfs(graph, 'A'))
