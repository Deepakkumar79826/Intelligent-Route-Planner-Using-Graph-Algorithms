# DFS module
"""
dfs.py

Depth First Search Traversal
"""


def dfs(graph, start):
    """
    DFS Traversal
    """

    visited = set()

    traversal_order = []

    def dfs_helper(node):

        visited.add(node)

        traversal_order.append(node)

        for neighbor, _ in graph.get_neighbors(node):

            if neighbor not in visited:

                dfs_helper(neighbor)

    dfs_helper(start)

    return traversal_order