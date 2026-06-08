"""
Unit Tests for BFS
"""

from src.graph import Graph
from src.bfs import bfs


def test_bfs():

    graph = Graph()

    graph.add_edge("A", "B", 1)
    graph.add_edge("A", "C", 1)
    graph.add_edge("B", "D", 1)

    result = bfs(graph, "A")

    assert result == [
        "A",
        "B",
        "C",
        "D"
    ]