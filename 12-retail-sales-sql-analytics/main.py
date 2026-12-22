
import os
import sqlite3
import pandas as pd

from database import import_sales_data


os.makedirs("output", exist_ok=True)

DATABASE_PATH = "sales.db"


def run_query(query):
    connection = sqlite3.connect(DATABASE_PATH)

    result = pd.read_sql_query(
        query,
        connection
    )

    connection.close()

    return result


def main():
    import_sales_data()

    print("\n=== RETAIL SALES ANALYTICS ===")

    # Total revenue
    revenue = run_query("""
        SELECT SUM(revenue) AS total_revenue
        FROM sales
    """)

    print("\nTotal Revenue:")
    print(revenue)

    # Total transactions
    transactions = run_query("""
        SELECT COUNT(*) AS total_transactions
        FROM sales
    """)

    print("\nTotal Transactions:")
    print(transactions)

    # Revenue by product
    product_sales = run_query("""
        SELECT product, SUM(revenue) AS total_revenue
        FROM sales
        GROUP BY product
        ORDER BY total_revenue DESC
    """)

    print("\nRevenue by Product:")
    print(product_sales)

    # Revenue by category
    category_sales = run_query("""
        SELECT category, SUM(revenue) AS total_revenue
        FROM sales
        GROUP BY category
        ORDER BY total_revenue DESC
    """)

    print("\nRevenue by Category:")
    print(category_sales)

    # Monthly revenue
    monthly_sales = run_query("""
        SELECT
            strftime('%Y-%m', transaction_date) AS month,
            SUM(revenue) AS total_revenue
        FROM sales
        GROUP BY month
        ORDER BY month
    """)

    print("\nMonthly Revenue:")
    print(monthly_sales)

    # Top customers
    top_customers = run_query("""
        SELECT
            customer_id,
            SUM(revenue) AS total_spending
        FROM sales
        GROUP BY customer_id
        ORDER BY total_spending DESC
        LIMIT 10
    """)

    print("\nTop Customers:")
    print(top_customers)

    # Export results
    product_sales.to_csv(
        "output/product_sales.csv",
        index=False
    )

    category_sales.to_csv(
        "output/category_sales.csv",
        index=False
    )

    monthly_sales.to_csv(
        "output/monthly_sales.csv",
        index=False
    )

    top_customers.to_csv(
        "output/top_customers.csv",
        index=False
    )

    print("\nAnalysis completed successfully.")


if __name__ == "__main__":
    main()
