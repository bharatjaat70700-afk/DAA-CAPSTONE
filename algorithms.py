# Social Network Algorithms
# BFS, DFS, Mutual Friends, Recommendations and Shortest Path

from collections import deque


# --------------------------------------------------
# 1. BREADTH FIRST SEARCH (BFS)
# --------------------------------------------------

def bfs(graph, start):
    """Explore the graph level by level."""

    if start not in graph:
        return []

    visited = {start}
    queue = deque([start])
    result = []

    while queue:
        user = queue.popleft()
        result.append(user)

        for friend in graph[user]:
            if friend not in visited:
                visited.add(friend)
                queue.append(friend)

    return result


# --------------------------------------------------
# 2. DEPTH FIRST SEARCH (DFS)
# --------------------------------------------------

def dfs(graph, start):
    """Explore as deeply as possible before backtracking."""

    if start not in graph:
        return []

    visited = set()
    stack = [start]
    result = []

    while stack:
        user = stack.pop()

        if user not in visited:
            visited.add(user)
            result.append(user)

            for friend in reversed(graph[user]):
                if friend not in visited:
                    stack.append(friend)

    return result


# --------------------------------------------------
# 3. MUTUAL FRIENDS
# --------------------------------------------------

def mutual_friends(graph, user1, user2):
    """Find common friends of two users."""

    if user1 not in graph or user2 not in graph:
        return []

    common = set(graph[user1]) & set(graph[user2])

    return sorted(common)


# --------------------------------------------------
# 4. FRIEND RECOMMENDATION
# --------------------------------------------------

def recommend_friends(graph, user):
    """Recommend users based on the number of mutual friends."""

    if user not in graph:
        return []

    recommendations = []

    for other_user in graph:

        # Do not recommend the user themselves
        if other_user == user:
            continue

        # Do not recommend existing friends
        if other_user in graph[user]:
            continue

        # Find mutual friends
        common = set(graph[user]) & set(graph[other_user])

        if common:
            recommendations.append(
                (other_user, len(common))
            )

    # Highest mutual connections first
    recommendations.sort(
        key=lambda item: (-item[1], item[0])
    )

    return recommendations


# --------------------------------------------------
# 5. SHORTEST CONNECTION PATH
# --------------------------------------------------

def shortest_path(graph, start, destination):
    """Find the shortest path between two users using BFS."""

    if start not in graph or destination not in graph:
        return []

    queue = deque([start])

    parent = {start: None}

    while queue:

        user = queue.popleft()

        if user == destination:
            break

        for friend in graph[user]:

            if friend not in parent:
                parent[friend] = user
                queue.append(friend)

    # Destination is unreachable
    if destination not in parent:
        return []

    # Reconstruct path
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = parent[current]

    return path[::-1]