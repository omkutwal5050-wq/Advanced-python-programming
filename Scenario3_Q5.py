"""
Electricity Bill Analysis System
Analyzes electricity bills using NumPy and Pandas.
"""

import numpy as np
import pandas as pd

BILL_LIMIT = 3000   # bills above this amount are flagged


# ---------------- Bill Analyzer Class ----------------
class BillAnalyzer:
    def __init__(self):
        self.consumer_ids = []
        self.names = []
        self.bills = []

    def add_consumer(self, consumer_id, name, bill):
        self.consumer_ids.append(consumer_id)
        self.names.append(name)
        self.bills.append(bill)

    def has_data(self):
        return len(self.bills) > 0

    def bill_array(self):
        # NumPy array of electricity bills
        return np.array(self.bills)

    def statistics(self):
        arr = self.bill_array()
        return {
            "Mean": np.mean(arr),
            "Median": np.median(arr),
            "Maximum": np.max(arr),
            "Minimum": np.min(arr),
        }

    def create_dataframe(self):
        # Pandas DataFrame of all consumers
        return pd.DataFrame({
            "Consumer ID": self.consumer_ids,
            "Name": self.names,
            "Bill Amount (Rs.)": self.bill_array(),
        })

# om kutwal sy-12 roll no. 70
    def high_bill_consumers(self, limit=BILL_LIMIT):
        df = self.create_dataframe()
        return df[df["Bill Amount (Rs.)"] > limit]


def print_menu():
    print("\n===== ELECTRICITY BILL ANALYSIS SYSTEM =====")
    print("1. Add consumer bills")
    print("2. Display all consumers (DataFrame)")
    print("3. Show bill statistics (mean, median, max, min)")
    print(f"4. Display consumers whose bill exceeds Rs.{BILL_LIMIT}")
    print("5. Exit")
    print("============================================")


def main():
    analyzer = BillAnalyzer()

    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            try:
                n = int(input("Enter number of consumers: ").strip())
            except ValueError:
                print("Invalid number entered.")
                continue
            for i in range(n):
                consumer_id = input(f"Enter consumer ID {i + 1}: ").strip()
                name = input(f"Enter consumer name {i + 1}: ").strip()
                try:
                    bill = float(input(f"Enter bill amount {i + 1}: ").strip())
                except ValueError:
                    print("Invalid bill amount. Consumer skipped.")
                    continue
                analyzer.add_consumer(consumer_id, name, bill)
            print(f"{n} consumer record(s) processed successfully.")

        elif choice == "2":
            if not analyzer.has_data():
                print("No bill records found.")
            else:
                print("\n--- All Consumers ---")
                print(analyzer.create_dataframe().to_string(index=False))

        elif choice == "3":
            if not analyzer.has_data():
                print("No bill records found.")
            else:
                print("\n--- Bill Statistics ---")
                for label, value in analyzer.statistics().items():
                    print(f"{label:<8}: Rs.{value:.2f}")

        elif choice == "4":
            if not analyzer.has_data():
                print("No bill records found.")
            else:
                high = analyzer.high_bill_consumers()
                print(f"\n--- Consumers with bill exceeding Rs.{BILL_LIMIT} ---")
                if high.empty:
                    print("No consumer exceeds the limit.")
                else:
                    print(high.to_string(index=False))

        elif choice == "5":
            print("Exiting the Electricity Bill Analysis System. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()