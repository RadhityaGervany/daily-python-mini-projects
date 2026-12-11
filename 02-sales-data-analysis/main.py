
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "sales_data.csv"
CHART_FILE = BASE_DIR / "monthly_sales.png"


def load_data():
    df = pd.read_csv(DATA_FILE)
    df["date"] = pd.to_datetime(df["date"])

    df["revenue"] = df["quantity"] * df["unit_price"]

    return df


def show_overview(df):
    print("\n========== SALES OVERVIEW ==========")

    total_revenue = df["revenue"].sum()
    total_products = df["quantity"].sum()
    total_transactions = len(df)

    print(f"Total Revenue: Rp{total_revenue:,.0f}")
    print(f"Products Sold: {total_products}")
    print(f"Transactions: {total_transactions}")


def analyze_category(df):
    print("\n========== REVENUE BY CATEGORY ==========")

    category_revenue = (
        df.groupby("category")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    print(category_revenue.to_string())


def analyze_monthly_sales(df):
    print("\n========== MONTHLY REVENUE ==========")

    df = df.copy()
    df["month"] = df["date"].dt.to_period("M").astype(str)

    monthly_revenue = df.groupby("month")["revenue"].sum()

    print(monthly_revenue.to_string())

    plt.figure(figsize=(9, 5))
    monthly_revenue.plot(kind="bar")

    plt.title("Monthly Sales Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue (Rp)")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(CHART_FILE)
    plt.close()

    print(f"\nChart saved to: {CHART_FILE.name}")


def main():
    df = load_data()

    show_overview(df)
    analyze_category(df)
    analyze_monthly_sales(df)


if __name__ == "__main__":
    main()
