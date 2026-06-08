"""
visualization.py

Graph Visualization Module

Uses:
- NetworkX
- Matplotlib
"""

import networkx as nx
import matplotlib.pyplot as plt
import os


class GraphVisualizer:

    def __init__(self, graph):
        self.graph = graph

    def build_network(self):

        G = nx.Graph()

        for node in self.graph.graph:

            for neighbor, weight in self.graph.graph[node]:

                G.add_edge(
                    node,
                    neighbor,
                    weight=weight
                )

        return G

    def display_graph(self):

        G = self.build_network()

        plt.figure(
            figsize=(10, 8)
        )

        pos = nx.spring_layout(
            G,
            seed=42
        )

        nx.draw(
            G,
            pos,
            with_labels=True,
            node_size=2500,
            font_size=10
        )

        edge_labels = nx.get_edge_attributes(
            G,
            'weight'
        )

        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels=edge_labels
        )

        plt.title(
            "Intelligent Route Planner Graph"
        )

        plt.show()

    def save_graph(self):

        if not os.path.exists("outputs"):
            os.makedirs("outputs")

        G = self.build_network()

        plt.figure(
            figsize=(10, 8)
        )

        pos = nx.spring_layout(
            G,
            seed=42
        )

        nx.draw(
            G,
            pos,
            with_labels=True,
            node_size=2500
        )

        edge_labels = nx.get_edge_attributes(
            G,
            'weight'
        )

        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels=edge_labels
        )

        plt.title(
            "Route Planner Graph"
        )

        plt.savefig(
            "outputs/graph_visualization.png"
        )

        plt.close()

        print(
            "\nGraph Image Saved Successfully!"
        )