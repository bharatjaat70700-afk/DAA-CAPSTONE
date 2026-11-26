# Main Program
# Social Network Connection and Recommendation Analysis

from graph import graph, display_graph

from algorithms import (
    bfs,
    dfs,
    mutual_friends,
    recommend_friends,
    shortest_path
)


def main():

    while True:

        print("\n====================================")
        print(" SOCIAL NETWORK ANALYSIS SYSTEM")
        print("====================================")

        print("1. Display Social Network")
        print("2. Perform BFS")
        print("3. Perform DFS")
        print("4. Find Mutual Friends")
        print("5. Recommend Friends")
        print("6. Find Shortest Connection Path")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        # Option 1: Display graph
        if choice == "1":

            display_graph()

        # Option 2: BFS
        elif choice == "2":

            user = input("Enter starting user: ").strip()

            result = bfs(graph, user)

            if result:
                print("BFS Traversal:", " -> ".join(result))
            else:
                print("User not found.")

        # Option 3: DFS
        elif choice == "3":

            user = input("Enter starting user: ").strip()

            result = dfs(graph, user)

            if result:
                print("DFS Traversal:", " -> ".join(result))
            else:
                print("User not found.")

        # Option 4: Mutual Friends
        elif choice == "4":

            user1 = input("Enter first user: ").strip()
            user2 = input("Enter second user: ").strip()

            if user1 not in graph or user2 not in graph:
                print("One or both users do not exist.")

            else:

                result = mutual_friends(
                    graph, user1, user2
                )

                if result:
                    print("Mutual Friends:", result)
                else:
                    print("No mutual friends found.")

        # Option 5: Friend Recommendations
        elif choice == "5":

            user = input("Enter user name: ").strip()

            result = recommend_friends(graph, user)

            if user not in graph:
                print("User not found.")

            elif result:

                print("\nRecommended Friends:")

                for name, count in result:
                    print(
                        name,
                        "- Mutual connections:",
                        count
                    )

            else:
                print("No recommendations available.")

        # Option 6: Shortest Path
        elif choice == "6":

            start = input("Enter starting user: ").strip()

            destination = input(
                "Enter destination user: "
            ).strip()

            path = shortest_path(
                graph, start, destination
            )

            if path:

                print(
                    "Shortest Path:",
                    " -> ".join(path)
                )

                print(
                    "Total Connections:",
                    len(path) - 1
                )

            else:
                print("No path found or invalid user.")

        # Option 7: Exit
        elif choice == "7":

            print(
                "Thank you for using "
                "Social Network Analysis!"
            )

            break

        # Invalid option
        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()