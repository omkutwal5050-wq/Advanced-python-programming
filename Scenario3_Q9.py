"""
Course Fee Analysis System
Analyzes course fees using NumPy and Pandas.
"""

import numpy as np
import pandas as pd

FEE_LIMIT = 25000   # courses above this fee are flagged


# ---------------- Fee Analyzer Class ----------------
class FeeAnalyzer:
    def __init__(self):
        self.course_names = []
        self.fees = []

    def add_course(self, course_name, fee):
        self.course_names.append(course_name)
        self.fees.append(fee)

    def has_data(self):
        return len(self.fees) > 0

    def fee_array(self):
        # NumPy array of course fees
        return np.array(self.fees)

    def statistics(self):
        arr = self.fee_array()
        return {
            "Average": np.mean(arr),
            "Maximum": np.max(arr),
            "Minimum": np.min(arr),
        }

    def create_dataframe(self):
        # Pandas DataFrame of all courses
        return pd.DataFrame({
            "Course Name": self.course_names,
            "Fee (Rs.)": self.fee_array(),
        })

    def expensive_courses(self, limit=FEE_LIMIT):
        df = self.create_dataframe()
# om kutwal sy-12 roll no. 70
        return df[df["Fee (Rs.)"] > limit]


def print_menu():
    print("\n===== COURSE FEE ANALYSIS SYSTEM =====")
    print("1. Add courses")
    print("2. Display all courses (DataFrame)")
    print("3. Show fee statistics (average, max, min)")
    print(f"4. Display courses whose fee is greater than Rs.{FEE_LIMIT}")
    print("5. Exit")
    print("=======================================")


def main():
    analyzer = FeeAnalyzer()

    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            try:
                n = int(input("Enter number of courses: ").strip())
            except ValueError:
                print("Invalid number entered.")
                continue
            for i in range(n):
                course_name = input(f"Enter course name {i + 1}: ").strip()
                try:
                    fee = float(input(f"Enter course fee {i + 1}: ").strip())
                except ValueError:
                    print("Invalid fee entered. Course skipped.")
                    continue
                analyzer.add_course(course_name, fee)
            print(f"{n} course record(s) processed successfully.")

        elif choice == "2":
            if not analyzer.has_data():
                print("No course records found.")
            else:
                print("\n--- All Courses ---")
                print(analyzer.create_dataframe().to_string(index=False))

        elif choice == "3":
            if not analyzer.has_data():
                print("No course records found.")
            else:
                print("\n--- Fee Statistics ---")
                for label, value in analyzer.statistics().items():
                    print(f"{label:<8}: Rs.{value:.2f}")

        elif choice == "4":
            if not analyzer.has_data():
                print("No course records found.")
            else:
                high = analyzer.expensive_courses()
                print(f"\n--- Courses with fee greater than Rs.{FEE_LIMIT} ---")
                if high.empty:
                    print("No course exceeds the limit.")
                else:
                    print(high.to_string(index=False))

        elif choice == "5":
            print("Exiting the Course Fee Analysis System. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()