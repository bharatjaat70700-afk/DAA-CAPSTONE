# Social Network Connection and Recommendation Analysis
# This file stores the social network graph.

graph = {
    "Rahul": ["Amit", "Priya"],
    "Amit": ["Rahul", "Neha"],
    "Priya": ["Rahul", "Neha", "Rohit"],
    "Neha": ["Amit", "Priya"],
    "Rohit": ["Priya"]
}


def display_graph():
    """Display all users and their connections."""
    print("\n===== SOCIAL NETWORK CONNECTIONS =====")

    for user, friends in graph.items():
        print(user, "->", ", ".join(friends))