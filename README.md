
# Social Network Connection and Recommendation Analysis

## Project Overview
This project is a Python-based social network analysis system.
It represents users as vertices and friendships as edges in a graph.

The system uses graph algorithms to explore user connections,
find mutual friends, recommend new friends, and calculate the
shortest connection path between two users.

## Problem Statement
Social networks contain many users connected through friendships.
This project uses graph representation and graph traversal
algorithms to analyse these connections efficiently.

## Objectives
- Represent a social network using a graph.
- Implement Breadth First Search (BFS).
- Implement Depth First Search (DFS).
- Find mutual friends between users.
- Recommend friends based on mutual connections.
- Find the shortest connection path between users.
- Compare BFS and DFS execution time on networks of different sizes.

## Technologies Used
- Python 3
- Visual Studio Code
- Graph Data Structure
- Git and GitHub

## Project Files
- main.py - Main menu and user interaction.
- graph.py - Social network graph data.
- algorithms.py - BFS, DFS, mutual friends, recommendations and shortest path.
- performance_analysis.py - Execution time comparison of BFS and DFS.

## Algorithms Used

### Breadth First Search (BFS)
BFS explores the graph level by level using a queue.

Time Complexity: O(V + E)
Space Complexity: O(V)

### Depth First Search (DFS)
DFS explores as deeply as possible before backtracking using a stack.

Time Complexity: O(V + E)
Space Complexity: O(V)

### Mutual Friends
Finds the common friends between two users using set intersection.

### Friend Recommendation
Recommends users who are not already friends, ranked by the
number of mutual connections.

### Shortest Connection Path
Uses BFS to find the shortest path between two users in an
unweighted graph.

Time Complexity: O(V + E)
Space Complexity: O(V)

## How to Run

Run the main application:

    python main.py

Run performance analysis:

    python performance_analysis.py

## Conclusion
This project demonstrates the use of graph data structures and
algorithms in social network analysis. BFS and DFS are used
to explore connections, while BFS is also used to determine
the shortest connection path in an unweighted graph.
