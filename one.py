"""
Movie Rating Analyzer
PS No. 33

Requirements:
    pip install pandas matplotlib

CSV format (movies.csv):
    Movie,Genre,Rating
    Inception,SciFi,8.8
    Titanic,Romance,7.9
    Interstellar,SciFi,8.6
"""

import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "movies.csv"


def load_and_clean_data(filename=CSV_FILE):
    """Load the CSV and remove missing, invalid, and duplicate rows."""
    try:
        data = pd.read_csv(filename)
    except FileNotFoundError:
        print(f"Error: '{filename}' was not found.")
        print("Place movies.csv in the same folder as this Python file.")
        return None
    except Exception as error:
        print(f"Could not read the CSV file: {error}")
        return None

    required_columns = {"Movie", "Genre", "Rating"}
    if not required_columns.issubset(data.columns):
        print("Error: CSV must contain these columns: Movie, Genre, Rating")
        return None

    # Remove rows with missing values in required columns.
    data = data.dropna(subset=["Movie", "Genre", "Rating"]).copy()

    # Clean text fields and convert ratings to numbers.
    data["Movie"] = data["Movie"].astype(str).str.strip()
    data["Genre"] = data["Genre"].astype(str).str.strip()
    data["Rating"] = pd.to_numeric(data["Rating"], errors="coerce")

    # Remove blank names/genres, non-numeric ratings, and ratings outside 0–10.
    data = data[
        (data["Movie"] != "")
        & (data["Genre"] != "")
        & data["Rating"].between(0, 10, inclusive="both")
    ].copy()

    # Remove duplicate movie/genre/rating records.
    data = data.drop_duplicates()

    if data.empty:
        print("No valid movie records found in the CSV file.")
        return None

    return data


def show_summary(data):
    """Display average, highest-rated, and lowest-rated movies."""
    average_rating = data["Rating"].mean()
    highest_index = data["Rating"].idxmax()
    lowest_index = data["Rating"].idxmin()

    highest_movie = data.loc[highest_index]
    lowest_movie = data.loc[lowest_index]

    print("\n------ Movie Rating Summary ------")
    print(f"Average rating: {average_rating:.2f}")
    print(
        f"Top rated: {highest_movie['Movie']} "
        f"({highest_movie['Rating']:.1f})"
    )
    print(
        f"Lowest rated: {lowest_movie['Movie']} "
        f"({lowest_movie['Rating']:.1f})"
    )


def show_genre_analysis(data):
    """Display genre-wise average ratings and create a bar chart."""
    genre_average = data.groupby("Genre")["Rating"].mean().sort_values(
        ascending=False
    )

    print("\n------ Genre-wise Average Ratings ------")
    for genre, average in genre_average.items():
        print(f"{genre}: {average:.2f}")

    best_genre = genre_average.idxmax()
    print(f"Best genre: {best_genre}")

    # Bar chart: genre-wise average rating.
    plt.figure(figsize=(8, 5))
    genre_average.plot(kind="bar")
    plt.title("Genre-wise Average Rating")
    plt.xlabel("Genre")
    plt.ylabel("Average Rating")
    plt.ylim(0, 10)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()


def show_movie_chart(data):
    """Create a bar chart of movie ratings."""
    plt.figure(figsize=(9, 5))
    plt.bar(data["Movie"], data["Rating"])
    plt.title("Movie Ratings")
    plt.xlabel("Movie")
    plt.ylabel("Rating")
    plt.ylim(0, 10)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()


def main():
    data = load_and_clean_data()
    if data is None:
        return

    while True:
        print("\n========== MOVIE RATING ANALYZER ==========")
        print("1. Summary (average, top-rated and lowest-rated movie)")
        print("2. Genre-wise average rating and bar chart")
        print("3. Movie rating bar chart")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            show_summary(data)
        elif choice == "2":
            show_genre_analysis(data)
        elif choice == "3":
            show_movie_chart(data)
        elif choice == "4":
            print("Thank you for using Movie Rating Analyzer!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
