# Graph implementation
"""
graph.py

Core Graph Data Structure
Uses Adjacency List Representation

Author: Deepak Kumar
Project: Intelligent Route Planner Using Graph Algorithms
"""

class Graph:
    def __init__(self):
        """
        Initialize an empty graph
        """
        self.graph = {}

    def add_node(self, node):
        """
        Add a new location/node
        """

        if node not in self.graph:
            self.graph[node] = []

    def add_edge(self, source, destination, weight):
        """
        Add weighted edge between two locations
        """

        self.add_node(source)
        self.add_node(destination)

        self.graph[source].append(
            (destination, weight)
        )

        self.graph[destination].append(
            (source, weight)
        )

    def get_neighbors(self, node):
        """
        Return neighbors of a node
        """

        return self.graph.get(node, [])

    def get_nodes(self):
        """
        Return all nodes
        """

        return list(self.graph.keys())

    def display_graph(self):
        """
        Print adjacency list
        """

        print("\n========== GRAPH ==========\n")

        for node in self.graph:

            print(f"{node} -> {self.graph[node]}")

        print("\n===========================\n")