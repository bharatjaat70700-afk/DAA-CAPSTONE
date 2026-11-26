# Performance Analysis of BFS and DFS
# This program compares traversal time on different graph sizes.

import random
import time

from algorithms import bfs, dfs


# --------------------------------------------------
# GENERATE A RANDOM SOCIAL NETWORK
# --------------------------------------------------

def generate_network(size):

    network = {
        str(i): []
        for i in range(size)
    }

    # Create a chain so every node is connected
    for i in range(size - 1):

        network[str(i)].append(str(i + 1))
        network[str(i + 1)].append(str(i))

    # Add random connections
    rng = random.Random(42)

    for _ in range(size * 3):

        a = str(rng.randrange(size))
        b = str(rng.randrange(size))

        if a != b and b not in network[a]:

            network[a].append(b)
            network[b].append(a)

    return network


# --------------------------------------------------
# MEASURE EXECUTION TIME
# --------------------------------------------------

def measure_time(algorithm, network, start_user, repeats=5):

    total_time = 0

    for _ in range(repeats):

        start = time.perf_counter()

        algorithm(network, start_user)

        end = time.perf_counter()

        total_time += (end - start)

    average_time = total_time / repeats

    return average_time


# --------------------------------------------------
# MAIN PERFORMANCE TEST
# --------------------------------------------------

def main():

    sizes = [10, 100, 500, 1000, 5000]

    print("\n==========================================")
    print(" BFS AND DFS PERFORMANCE ANALYSIS")
    print("==========================================")

    print(
        f"{'Users':<10}"
        f"{'BFS Time (s)':<20}"
        f"{'DFS Time (s)':<20}"
    )

    print("-" * 50)

    for size in sizes:

        network = generate_network(size)

        start_user = "0"

        bfs_time = measure_time(
            bfs, network, start_user
        )

        dfs_time = measure_time(
            dfs, network, start_user
        )

        print(
            f"{size:<10}"
            f"{bfs_time:<20.8f}"
            f"{dfs_time:<20.8f}"
        )

    print("\nAnalysis completed successfully.")


if __name__ == "__main__":
    main()