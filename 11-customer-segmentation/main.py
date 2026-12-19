
import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


# 1. Membuat folder output
os.makedirs("output", exist_ok=True)


# 2. Membaca dataset
df = pd.read_csv("data/transactions.csv")

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"]
)

print("=== DATASET INFORMATION ===")
print("Total transactions:", len(df))
print("Total customers:", df["customer_id"].nunique())


# 3. Menentukan tanggal referensi
reference_date = pd.Timestamp("2026-01-01")


# 4. Menghitung RFM
rfm = df.groupby("customer_id").agg(
    Recency=(
        "transaction_date",
        lambda x: (reference_date - x.max()).days
    ),
    Frequency=(
        "transaction_date",
        "count"
    ),
    Monetary=(
        "amount",
        "sum"
    )
).reset_index()

print("\n=== RFM ANALYSIS ===")
print(rfm.head())


# 5. Transformasi log untuk mengurangi skewness
features = ["Recency", "Frequency", "Monetary"]

rfm_scaled_input = rfm[features].apply(
    lambda column: __import__("numpy").log1p(column)
)


# 6. Standardisasi fitur
scaler = StandardScaler()

scaled_data = scaler.fit_transform(
    rfm_scaled_input
)


# 7. Membuat model K-Means
model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

rfm["Cluster"] = model.fit_predict(scaled_data)


# 8. Evaluasi clustering
score = silhouette_score(
    scaled_data,
    rfm["Cluster"]
)

print("\n=== CLUSTERING EVALUATION ===")
print("Number of clusters:", model.n_clusters)
print(f"Silhouette Score: {score:.4f}")


# 9. Menganalisis karakteristik cluster
cluster_summary = rfm.groupby("Cluster")[
    features
].mean().round(2)

cluster_summary["Customer_Count"] = (
    rfm.groupby("Cluster")["customer_id"].count()
)

print("\n=== CLUSTER SUMMARY ===")
print(cluster_summary)


# 10. Memberikan label berdasarkan karakteristik
# Cluster dengan Frequency dan Monetary tinggi
# serta Recency rendah dianggap lebih bernilai.

summary = cluster_summary.copy()

summary["Value_Index"] = (
    summary["Frequency"].rank(pct=True)
    + summary["Monetary"].rank(pct=True)
    + (1 - summary["Recency"].rank(pct=True))
)

ranked_clusters = summary["Value_Index"].sort_values(
    ascending=False
).index.tolist()

segment_names = {
    ranked_clusters[0]: "High Value",
    ranked_clusters[1]: "Regular",
    ranked_clusters[2]: "At Risk"
}

rfm["Segment"] = rfm["Cluster"].map(segment_names)

print("\n=== CUSTOMER SEGMENTS ===")
print(rfm["Segment"].value_counts())


# 11. Menyimpan hasil RFM
rfm.to_csv(
    "output/customer_segments.csv",
    index=False
)

cluster_summary.to_csv(
    "output/cluster_summary.csv"
)


# 12. Visualisasi distribusi segmen
segment_counts = rfm["Segment"].value_counts()

plt.figure(figsize=(8, 5))

segment_counts.plot(
    kind="bar",
    rot=0
)

plt.title("Customer Segmentation Distribution")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig(
    "output/segment_distribution.png",
    dpi=300
)

plt.close()


# 13. Visualisasi Frequency dan Monetary
plt.figure(figsize=(9, 6))

for segment in rfm["Segment"].unique():
    subset = rfm[rfm["Segment"] == segment]

    plt.scatter(
        subset["Frequency"],
        subset["Monetary"],
        label=segment,
        s=50
    )

plt.title("Customer Segmentation")
plt.xlabel("Frequency")
plt.ylabel("Monetary")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "output/customer_segmentation.png",
    dpi=300
)

plt.close()


print("\nAnalysis completed successfully.")
print("Results saved in the output folder.")
