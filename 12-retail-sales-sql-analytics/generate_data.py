
import os
import random
import pandas as pd

random.seed(42)

os.makedirs("data", exist_ok=True)

products = {
    "Laptop": ("Electronics", 8500000),
    "Smartphone": ("Electronics", 4500000),
    "Headphones": ("Accessories", 350000),
    "Keyboard": ("Accessories", 250000),
    "Monitor": ("Electronics", 2200000),
    "Mouse": ("Accessories", 150000),
    "Desk": ("Furniture", 1200000),
    "Chair": ("Furniture", 950000)
}

customers = [
    f"CUST{i:03d}"
    for i in range(1, 31)
]

records = []

for transaction_id in range(1, 501):
    product = random.choice(list(products.keys()))
    category, price = products[product]

    quantity = random.randint(1, 5)

    date = pd.Timestamp("2026-01-01") + pd.Timedelta(
        days=random.randint(0, 364)
    )

    records.append({
        "transaction_id": transaction_id,
        "customer_id": random.choice(customers),
        "transaction_date": date.strftime("%Y-%m-%d"),
        "product": product,
        "category": category,
        "quantity": quantity,
        "price": price,
        "revenue": quantity * price
    })

df = pd.DataFrame(records)

df.to_csv(
    "data/sales.csv",
    index=False
)

print("Sales dataset generated successfully.")
print("Total transactions:", len(df))
print("Total customers:", df["customer_id"].nunique())
print("Total revenue:", df["revenue"].sum())
