"""
====================================================
 Intelligent Route Planner Using Graph Algorithms
====================================================

Features:
✔ Graph Representation
✔ BFS Traversal
✔ DFS Traversal
✔ Dijkstra Shortest Path
✔ Route Reconstruction
✔ Route Summary Report
✔ File Saving
✔ Error Handling

Author: Deepak Kumar
====================================================
"""

from src.graph import Graph
from src.bfs import bfs
from src.dfs import dfs
from src.dijkstra import dijkstra

from src.visualization import (
    GraphVisualizer
)

from src.graph_stats import (
    GraphStats
)

from src.route_reconstruction import (
    reconstruct_path,
    display_route
)

from src.route_summary import RouteSummary

from src.file_handler import FileHandler

from src.utils import (
    validate_location,
    print_locations,
    print_header,
    print_error,
    print_success,
    print_separator
)


# ====================================================
# CREATE SAMPLE CITY GRAPH
# ====================================================

def create_city_graph():

    graph = Graph()

    graph.add_edge("Home", "Mall", 4)
    graph.add_edge("Home", "School", 2)

    graph.add_edge("Mall", "Hospital", 5)

    graph.add_edge("School", "Hospital", 8)

    graph.add_edge("School", "Office", 10)

    graph.add_edge("Hospital", "Office", 2)

    graph.add_edge("Hospital", "Airport", 6)

    graph.add_edge("Office", "Airport", 3)

    return graph


# ====================================================
# MENU
# ====================================================

def display_menu():

    print("\n")

    print("=" * 60)

    print("INTELLIGENT ROUTE PLANNER".center(60))

    print("=" * 60)

    print("1. Display Graph")

    print("2. Show Locations")

    print("3. BFS Traversal")

    print("4. DFS Traversal")

    print("5. Find Shortest Route")

    print("6. Graph Statistics")

    print("7. Visualize Graph")

    print("8. Save Graph Image")

    print("9. Exit")

    print("=" * 60)


# ====================================================
# BFS OPTION
# ====================================================

def run_bfs(graph):

    print_locations(graph)

    start = input(
        "\nEnter Starting Location: "
    )

    if not validate_location(
            graph,
            start):

        print_error(
            "Location Not Found!"
        )

        return

    traversal = bfs(
        graph,
        start
    )

    print_header(
        "BFS TRAVERSAL"
    )

    print(
        " -> ".join(traversal)
    )


# ====================================================
# DFS OPTION
# ====================================================

def run_dfs(graph):

    print_locations(graph)

    start = input(
        "\nEnter Starting Location: "
    )

    if not validate_location(
            graph,
            start):

        print_error(
            "Location Not Found!"
        )

        return

    traversal = dfs(
        graph,
        start
    )

    print_header(
        "DFS TRAVERSAL"
    )

    print(
        " -> ".join(traversal)
    )


# ====================================================
# SHORTEST ROUTE OPTION
# ====================================================

def run_shortest_path(graph):

    print_locations(graph)

    source = input(
        "\nEnter Source: "
    )

    destination = input(
        "Enter Destination: "
    )

    if not validate_location(
            graph,
            source):

        print_error(
            "Invalid Source Location!"
        )

        return

    if not validate_location(
            graph,
            destination):

        print_error(
            "Invalid Destination Location!"
        )

        return

    distances, previous_nodes = dijkstra(
        graph,
        source
    )

    shortest_path = reconstruct_path(
        previous_nodes,
        source,
        destination
    )

    if not shortest_path:

        print_error(
            "No Route Found!"
        )

        return

    display_route(
        shortest_path
    )

    summary = RouteSummary(
        source,
        destination,
        shortest_path,
        distances[destination]
    )

    summary.display_summary()

    FileHandler.save_report(
        "outputs/route_report.txt",
        summary.generate_summary()
    )

    print_success(
        "Route Report Saved Successfully!"
    )


# ====================================================
# MAIN PROGRAM
# ====================================================

def main():

    graph = create_city_graph()

    print_header(
        "WELCOME TO INTELLIGENT ROUTE PLANNER"
    )

    while True:

        display_menu()

        choice = input(
            "\nEnter Choice: "
        )

        if choice == "1":

            print_header(
                "GRAPH STRUCTURE"
            )

            graph.display_graph()

        elif choice == "2":

            print_locations(
                graph
            )

        elif choice == "3":

            run_bfs(
                graph
            )

        elif choice == "4":

            run_dfs(
                graph
            )

        elif choice == "5":

            run_shortest_path(
                graph
            )

        elif choice == "6":

            stats = GraphStats(
            graph
        )

            stats.display_stats()

        elif choice == "7":

            visualizer = GraphVisualizer(
                graph
            )

            visualizer.display_graph()

        elif choice == "8":

            visualizer = GraphVisualizer(
                graph
            )

            visualizer.save_graph()

        elif choice == "9":

            print_header(
                "THANK YOU"
            )

            break

# ====================================================
# ENTRY POINT
# ====================================================

if __name__ == "__main__":
    main()

        