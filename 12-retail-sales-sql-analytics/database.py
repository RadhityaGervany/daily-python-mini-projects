
import sqlite3
import os
import pandas as pd


DATABASE_PATH = "sales.db"


def create_database():
    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            transaction_id INTEGER PRIMARY KEY,
            customer_id TEXT NOT NULL,
            transaction_date TEXT NOT NULL,
            product TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price INTEGER NOT NULL,
            revenue INTEGER NOT NULL
        )
    """)

    connection.commit()
    return connection


def import_sales_data():
    if not os.path.exists("data/sales.csv"):
        raise FileNotFoundError(
            "Dataset not found. Run generate_data.py first."
        )

    df = pd.read_csv("data/sales.csv")

    connection = create_database()

    df.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()

    print("Sales data imported into SQLite.")


if __name__ == "__main__":
    import_sales_data()
