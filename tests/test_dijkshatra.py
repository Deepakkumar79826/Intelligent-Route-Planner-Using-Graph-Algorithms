"""
Unit Tests for Dijkstra
"""

from src.graph import Graph
from src.dijkstra import dijkstra


def test_dijkstra():

    graph = Graph()

    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("C", "D", 3)

    distances, _ = dijkstra(
        graph,
        "A"
    )

    assert distances["D"] == 5