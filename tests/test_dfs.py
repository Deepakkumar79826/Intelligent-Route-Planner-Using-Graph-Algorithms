"""
Unit Tests for DFS
"""

from src.graph import Graph
from src.dfs import dfs


def test_dfs():

    graph = Graph()

    graph.add_edge("A", "B", 1)
    graph.add_edge("A", "C", 1)
    graph.add_edge("B", "D", 1)

    result = dfs(
        graph,
        "A"
    )

    assert result[0] == "A"

    assert "D" in result