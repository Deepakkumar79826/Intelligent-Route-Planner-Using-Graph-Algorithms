"""
utils.py

Helper Functions
"""


def validate_location(
        graph,
        location):
    """
    Validate node exists
    """

    if location in graph.get_nodes():
        return True

    return False


def print_locations(graph):
    """
    Display available locations
    """

    print("\nAvailable Locations")

    print("-" * 30)

    for location in graph.get_nodes():

        print(location)

    print("-" * 30)


def print_header(title):

    print("\n")

    print("=" * 60)

    print(title.center(60))

    print("=" * 60)


def print_success(message):

    print(
        f"\n[SUCCESS] {message}"
    )


def print_error(message):

    print(
        f"\n[ERROR] {message}"
    )


def print_separator():

    print("-" * 60)