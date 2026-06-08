"""
graph_stats.py

Graph Analytics
"""


class GraphStats:

    def __init__(self, graph):

        self.graph = graph

    def total_locations(self):

        return len(
            self.graph.get_nodes()
        )

    def total_roads(self):

        roads = 0

        for node in self.graph.graph:

            roads += len(
                self.graph.graph[node]
            )

        return roads // 2

    def display_stats(self):

        print("\n")

        print("=" * 50)

        print("GRAPH ANALYTICS")

        print("=" * 50)

        print(
            f"Total Locations : {self.total_locations()}"
        )

        print(
            f"Total Roads     : {self.total_roads()}"
        )

        print("=" * 50)