
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "messy_data.csv"
OUTPUT_FILE = BASE_DIR / "cleaned_data.csv"


def load_data():
    """Load employee data from CSV."""
    df = pd.read_csv(INPUT_FILE)

    print("\n=== ORIGINAL DATA ===")
    print(df)
    print(f"\nOriginal rows: {len(df)}")

    return df


def inspect_data(df):
    """Display missing values and duplicate records."""
    print("\n=== DATA INSPECTION ===")

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())


def clean_data(df):
    """Clean and standardize the dataset."""
    print("\n=== DATA CLEANING ===")

    # Remove duplicate records
    df = df.drop_duplicates()

    # Convert age and salary into numeric values
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

    # Standardize text values
    df["name"] = df["name"].str.strip().str.title()
    df["department"] = df["department"].str.strip().str.title()
    df["city"] = df["city"].str.strip().str.title()

    # Fill missing values using median
    df["age"] = df["age"].fillna(df["age"].median())
    df["salary"] = df["salary"].fillna(df["salary"].median())

    return df


def analyze_data(df):
    """Display basic statistics after cleaning."""
    print("\n=== CLEANED DATA SUMMARY ===")

    print(f"Total employees: {len(df)}")
    print(f"Average age: {df['age'].mean():.1f}")
    print(f"Average salary: Rp{df['salary'].mean():,.0f}")

    print("\nEmployees by department:")
    print(df["department"].value_counts())

    print("\nAverage salary by department:")
    print(
        df.groupby("department")["salary"]
        .mean()
        .sort_values(ascending=False)
    )


def save_data(df):
    """Save the cleaned dataset to a new CSV file."""
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"\nCleaned data saved to: {OUTPUT_FILE.name}")


def main():
    df = load_data()

    inspect_data(df)

    cleaned_df = clean_data(df)

    print("\n=== CLEANED DATA ===")
    print(cleaned_df)

    analyze_data(cleaned_df)

    save_data(cleaned_df)


if __name__ == "__main__":
    main()
