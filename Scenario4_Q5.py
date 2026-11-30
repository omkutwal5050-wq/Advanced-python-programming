"""
Hospital Patient Record System
Reads patient records from patients.csv, displays them and searches by Patient ID.
"""

import csv

CSV_FILE = "patients.csv"


# ---------------- Patient Record System Class ----------------
class PatientRecordSystem:
    def __init__(self, filename):
        self.filename = filename
        self.patients = []

    def load_records(self):
        # 'with' statement closes the file automatically after reading
        try:
            with open(self.filename, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.patients = list(reader)
            print(f"{len(self.patients)} patient record(s) loaded from {self.filename}")
            return True
        except FileNotFoundError:
            print(f"Error: '{self.filename}' not found.")
            return False

    def display_all(self):
        print("\n--- All Patient Details ---")
        if not self.patients:
            print("No patient records found.")
            return
        print(f"{'ID':<8}{'Name':<18}{'Age':<6}{'Disease':<18}{'Doctor'}")
        print("-" * 60)
        for p in self.patients:
            print(f"{p['patient_id']:<8}{p['name']:<18}{p['age']:<6}{p['disease']:<18}{p['doctor']}")

# om kutwal sy-12 roll no. 70
    def search_by_id(self, patient_id):
        for p in self.patients:
            if p["patient_id"].lower() == patient_id.lower():
                return p
        return None


def print_menu():
    print("\n===== HOSPITAL PATIENT RECORD SYSTEM =====")
    print("1. Display all patient details")
    print("2. Search patient by Patient ID")
    print("3. Exit")
    print("==========================================")


def main():
    system = PatientRecordSystem(CSV_FILE)
    if not system.load_records():
        return

    while True:
        print_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            system.display_all()

        elif choice == "2":
            patient_id = input("Enter Patient ID to search: ").strip()
            patient = system.search_by_id(patient_id)
            if patient:
                print("\nPatient Found:")
                print(f"ID      : {patient['patient_id']}")
                print(f"Name    : {patient['name']}")
                print(f"Age     : {patient['age']}")
                print(f"Disease : {patient['disease']}")
                print(f"Doctor  : {patient['doctor']}")
            else:
                print("Patient not found.")

        elif choice == "3":
            print("Exiting the Hospital Patient Record System. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 3.")


if __name__ == "__main__":
    main()