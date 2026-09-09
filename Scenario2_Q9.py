"""
9. 0/1 Knapsack Problem
Determine the maximum value that can be carried in a bag of limited capacity
using Dynamic Programming.
"""


def knapsack_max_value(values, weights, capacity):
    n = len(values)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


def get_items_from_user():
    n = int(input("Enter number of items: ").strip())
    weights, values = [], []
    for i in range(n):
        w = int(input(f"Enter weight of item {i + 1}: ").strip())
        v = int(input(f"Enter value of item {i + 1}: ").strip())
        weights.append(w)
        values.append(v)
    capacity = int(input("Enter bag capacity: ").strip())
    return values, weights, capacity


def print_menu():
    #om kutwal sy 12 roll no : 70
    print("\n===== 0/1 KNAPSACK PROBLEM =====")
    print("1. Enter items and find maximum obtainable value")
    print("2. Run built-in example")
    print("3. Exit")
    print("=================================")


def main():
    while True:
        print_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            values, weights, capacity = get_items_from_user()
            max_value = knapsack_max_value(values, weights, capacity)
            print(f"\nMaximum obtainable value: {max_value}")

        elif choice == "2":
            values = [60, 100, 120]
            weights = [10, 20, 30]
            capacity = 50
            max_value = knapsack_max_value(values, weights, capacity)
            print(f"\nWeights: {weights}")
            print(f"Values: {values}")
            print(f"Bag capacity: {capacity}")
            print(f"Maximum obtainable value: {max_value}")

        elif choice == "3":
            print("Exiting the Knapsack Program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 3.")


if __name__ == "__main__":
    main()