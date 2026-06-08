"""
route_reconstruction.py

Responsible for rebuilding the shortest path
from source to destination.
"""


def reconstruct_path(previous_nodes, source, destination):
    """
    Reconstruct shortest route.

    Parameters:
        previous_nodes (dict)
        source (str)
        destination (str)

    Returns:
        list
    """

    path = []

    current = destination

    while current is not None:

        path.append(current)

        current = previous_nodes[current]

    path.reverse()

    if len(path) == 0:
        return []

    if path[0] != source:
        return []

    return path


def display_route(path):
    """
    Display route in formatted style
    """

    if not path:
        print("\nNo Route Found")
        return

    print("\nOptimized Route")

    print("-" * 40)

    print(" -> ".join(path))

    print("-" * 40)