"""
Movie Collection System
Reads movie records from movies.csv, displays them, searches by Movie ID
and searches by title using Regular Expressions.
"""

import csv
import re

CSV_FILE = "movies.csv"


# ---------------- Movie Collection Class ----------------
class MovieCollection:
    def __init__(self, filename):
        self.filename = filename
        self.movies = []

    def load_records(self):
        # 'with' statement closes the file automatically after reading
        try:
            with open(self.filename, "r", newline="", encoding="utf-8") as file:
                self.movies = list(csv.DictReader(file))
            print(f"{len(self.movies)} movie record(s) loaded from {self.filename}")
            return True
        except FileNotFoundError:
            print(f"Error: '{self.filename}' not found.")
            return False

    def print_movies(self, movies):
        print(f"{'ID':<8}{'Title':<20}{'Genre':<12}{'Year':<7}{'Rating'}")
        print("-" * 56)
        for m in movies:
            print(f"{m['movie_id']:<8}{m['title']:<20}{m['genre']:<12}{m['year']:<7}{m['rating']}")

    def display_all(self):
        print("\n--- All Movie Information ---")
        if not self.movies:
            print("No movie records found.")
            return
        self.print_movies(self.movies)

    def search_by_id(self, movie_id):
        for m in self.movies:
            if m["movie_id"].lower() == movie_id.lower():
                return m
        return None

    def search_by_title(self, pattern):
        # Regular expression search on the movie title
        regex = re.compile(pattern, re.IGNORECASE)
# om kutwal sy-12 roll no. 70
        return [m for m in self.movies if regex.search(m["title"])]


def print_menu():
    print("\n===== MOVIE COLLECTION SYSTEM =====")
    print("1. Display all movie information")
    print("2. Search movie by Movie ID")
    print("3. Search movies by title (Regular Expression)")
    print("4. Exit")
    print("===================================")


def main():
    collection = MovieCollection(CSV_FILE)
    if not collection.load_records():
        return

    while True:
        print_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            collection.display_all()

        elif choice == "2":
            movie_id = input("Enter Movie ID to search: ").strip()
            movie = collection.search_by_id(movie_id)
            if movie:
                print("\nMovie Found:")
                print(f"ID     : {movie['movie_id']}")
                print(f"Title  : {movie['title']}")
                print(f"Genre  : {movie['genre']}")
                print(f"Year   : {movie['year']}")
                print(f"Rating : {movie['rating']}")
            else:
                print("Movie not found.")

        elif choice == "3":
            pattern = input("Enter title pattern (e.g. ^The, man$, Sci|Dark): ").strip()
            try:
                results = collection.search_by_title(pattern)
            except re.error:
                print("Invalid regular expression.")
                continue
            print(f"\n--- Movies matching '{pattern}' ---")
            if results:
                collection.print_movies(results)
            else:
                print("No matching movies found.")

        elif choice == "4":
            print("Exiting the Movie Collection System. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()