# BFS module
"""
bfs.py

Breadth First Search Traversal
"""

from collections import deque


def bfs(graph, start):
    """
    Perform BFS Traversal
    """

    visited = set()

    queue = deque()

    traversal_order = []

    queue.append(start)

    while queue:

        current = queue.popleft()

        if current not in visited:

            visited.add(current)

            traversal_order.append(current)

            for neighbor, _ in graph.get_neighbors(current):

                if neighbor not in visited:
                    queue.append(neighbor)

    return traversal_order