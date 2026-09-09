"""
5. Coin Change Problem
Determine the minimum number of coins required to make a given amount
using Dynamic Programming.
"""


def min_coins(coins, amount):
    # dp[i] = minimum coins needed to make amount i
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1

    return dp[amount] if dp[amount] != float("inf") else -1


def get_coins_from_user():
    coins_input = input("Enter coin denominations (space-separated): ").strip()
    coins = [int(c) for c in coins_input.split()]
    amount = int(input("Enter target amount: ").strip())
    return coins, amount


def print_menu():
    #om kutwal sy 12 roll no : 70
    print("\n===== COIN CHANGE PROBLEM =====")
    print("1. Enter coins and amount to find minimum coins")
    print("2. Run built-in example")
    print("3. Exit")
    print("================================")


def main():
    while True:
        print_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            coins, amount = get_coins_from_user()
            result = min_coins(coins, amount)
            if result == -1:
                print(f"\nIt is not possible to make amount {amount} with the given coins.")
            else:
                print(f"\nMinimum number of coins required: {result}")

        elif choice == "2":
            coins = [1, 2, 5]
            amount = 11
            result = min_coins(coins, amount)
            print(f"\nCoins: {coins}")
            print(f"Amount: {amount}")
            print(f"Minimum number of coins required: {result}")

        elif choice == "3":
            print("Exiting the Coin Change Program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 3.")


if __name__ == "__main__":
    main()