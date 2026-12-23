from pathlib import Path

import numpy as np
import pandas as pd


def main():
    rng = np.random.default_rng(42)
    n = 1000

    tenure = rng.integers(1, 73, n)
    monthly_charge = rng.uniform(50_000, 500_000, n)
    complaints = rng.poisson(1.5, n)
    usage = rng.integers(1, 31, n)

    # Peluang churn sintetis untuk latihan
    logit = (
        -1.0
        - 0.035 * tenure
        + 0.000004 * monthly_charge
        + 0.65 * complaints
        - 0.045 * usage
    )

    probability = 1 / (1 + np.exp(-logit))
    churn = rng.binomial(1, probability)

    df = pd.DataFrame({
        "customer_id": [
            f"CUST{i:04d}" for i in range(1, n + 1)
        ],
        "tenure_months": tenure,
        "monthly_charge": monthly_charge.round(2),
        "complaints": complaints,
        "usage_days": usage,
        "churn": churn
    })

    Path("data").mkdir(exist_ok=True)
    df.to_csv("data/customers.csv", index=False)

    print("Dataset berhasil dibuat.")
    print("Jumlah pelanggan:", len(df))
    print("\nDistribusi target:")
    print(df["churn"].value_counts())


if __name__ == "__main__":
    main()