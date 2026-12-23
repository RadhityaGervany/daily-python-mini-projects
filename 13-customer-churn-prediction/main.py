from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    ConfusionMatrixDisplay
)


def main():
    Path("output").mkdir(exist_ok=True)

    df = pd.read_csv("data/customers.csv")

    features = [
        "tenure_months",
        "monthly_charge",
        "complaints",
        "usage_days"
    ]

    X = df[features]
    y = df["churn"]

    # 1. Membagi dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # 2. Membuat pipeline model
    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(
            random_state=42,
            max_iter=1000
        ))
    ])

    # 3. Training
    model.fit(X_train, y_train)

    # 4. Prediksi
    y_pred = model.predict(X_test)

    # 5. Evaluasi model
    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(
            y_test, y_pred, zero_division=0
        ),
        "recall": recall_score(
            y_test, y_pred, zero_division=0
        ),
        "f1_score": f1_score(
            y_test, y_pred, zero_division=0
        )
    }

    print("=== CHURN PREDICTION ===")
    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))

    print("\n=== MODEL EVALUATION ===")

    for name, value in metrics.items():
        print(f"{name}: {value:.4f}")

    # 6. Menyimpan hasil evaluasi
    pd.DataFrame([metrics]).to_csv(
        "output/evaluation.csv",
        index=False
    )

    # 7. Visualisasi confusion matrix
    ConfusionMatrixDisplay.from_predictions(
        y_test,
        y_pred,
        display_labels=["No Churn", "Churn"],
        cmap="Blues"
    )

    plt.title("Customer Churn Confusion Matrix")
    plt.tight_layout()
    plt.savefig(
        "output/confusion_matrix.png",
        dpi=300
    )
    plt.close()

    # 8. Menyimpan pipeline model
    joblib.dump(
        model,
        "output/churn_model.joblib"
    )

    print("\nModel dan hasil evaluasi berhasil disimpan.")


if __name__ == "__main__":
    main()