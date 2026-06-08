# Dijkstra module
"""
dijkstra.py

Shortest Path Algorithm
Using Priority Queue (Min Heap)
"""

import heapq


def dijkstra(graph, start):
    """
    Dijkstra Algorithm

    Returns:
    distances
    previous_nodes
    """

    distances = {}

    previous_nodes = {}

    priority_queue = []

    for node in graph.get_nodes():

        distances[node] = float("inf")

        previous_nodes[node] = None

    distances[start] = 0

    heapq.heappush(
        priority_queue,
        (0, start)
    )

    while priority_queue:

        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph.get_neighbors(
                current_node):

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance

                previous_nodes[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (
                        distance,
                        neighbor
                    )
                )

    return distances, previous_nodes