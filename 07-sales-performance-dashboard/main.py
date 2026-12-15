
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "output"


def load_data():
    """Load and prepare sales dataset."""
    df = pd.read_csv(DATA_FILE)

    df["date"] = pd.to_datetime(df["date"])
    df["revenue"] = df["quantity"] * df["unit_price"]

    return df


def show_overview(df):
    """Display general sales statistics."""
    print("\n=== SALES OVERVIEW ===")

    total_revenue = df["revenue"].sum()
    total_transactions = len(df)
    total_quantity = df["quantity"].sum()
    average_transaction = df["revenue"].mean()

    print(f"Total Revenue: Rp{total_revenue:,.0f}")
    print(f"Transactions: {total_transactions}")
    print(f"Products Sold: {total_quantity}")
    print(f"Average Revenue: Rp{average_transaction:,.0f}")


def analyze_categories(df):
    """Analyze revenue by product category."""
    category_sales = (
        df.groupby("category")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n=== REVENUE BY CATEGORY ===")
    print(category_sales)

    return category_sales


def analyze_monthly_sales(df):
    """Calculate monthly revenue."""
    monthly_sales = (
        df.groupby(df["date"].dt.to_period("M"))["revenue"]
        .sum()
    )

    monthly_sales.index = monthly_sales.index.astype(str)

    print("\n=== MONTHLY SALES ===")
    print(monthly_sales)

    return monthly_sales


def analyze_top_products(df):
    """Find products with the highest revenue."""
    product_sales = (
        df.groupby("product")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n=== TOP PRODUCTS ===")
    print(product_sales)

    return product_sales


def create_visualizations(category_sales, monthly_sales, product_sales):
    """Generate sales charts."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    # Revenue by category
    category_sales.plot(kind="bar", title="Revenue by Category")
    plt.ylabel("Revenue (IDR)")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "category_sales.png")
    plt.close()

    # Monthly revenue
    monthly_sales.plot(kind="line", marker="o", title="Monthly Revenue")
    plt.ylabel("Revenue (IDR)")
    plt.xlabel("Month")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_sales.png")
    plt.close()

    # Top products
    product_sales.plot(kind="bar", title="Revenue by Product")
    plt.ylabel("Revenue (IDR)")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_products.png")
    plt.close()

    print("\nVisualizations saved successfully!")


def main():
    df = load_data()

    show_overview(df)

    category_sales = analyze_categories(df)
    monthly_sales = analyze_monthly_sales(df)
    product_sales = analyze_top_products(df)

    create_visualizations(
        category_sales,
        monthly_sales,
        product_sales
    )


if __name__ == "__main__":
    main()
