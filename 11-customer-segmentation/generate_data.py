
import os
import numpy as np
import pandas as pd

np.random.seed(42)

os.makedirs("data", exist_ok=True)

customer_count = 100
transaction_count = 1000

customers = [
    f"CUST{i:03d}"
    for i in range(1, customer_count + 1)
]

transactions = []

start_date = pd.Timestamp("2025-01-01")
end_date = pd.Timestamp("2025-12-31")

for _ in range(transaction_count):
    customer = np.random.choice(customers)

    transaction_date = start_date + pd.Timedelta(
        days=np.random.randint(
            0,
            (end_date - start_date).days + 1
        )
    )

    amount = np.random.randint(50_000, 2_000_000)

    transactions.append({
        "customer_id": customer,
        "transaction_date": transaction_date,
        "amount": amount
    })

df = pd.DataFrame(transactions)

df.to_csv(
    "data/transactions.csv",
    index=False
)

print("Dataset successfully generated.")
print("Total transactions:", len(df))
print("Total customers:", df["customer_id"].nunique())
