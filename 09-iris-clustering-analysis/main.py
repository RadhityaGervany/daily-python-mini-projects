
import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score


# 1. Membuat folder output
os.makedirs("output", exist_ok=True)


# 2. Memuat dataset Iris
iris = load_iris()

df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

df["actual_species"] = [
    iris.target_names[label]
    for label in iris.target
]

print("=== DATASET INFORMATION ===")
print("Jumlah baris:", len(df))
print("Jumlah kolom:", len(df.columns))
print("\nContoh data:")
print(df.head())


# 3. Standardisasi data
features = iris.feature_names

scaler = StandardScaler()
scaled_data = scaler.fit_transform(df[features])


# 4. Membuat model K-Means
model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["cluster"] = model.fit_predict(scaled_data)


# 5. Evaluasi clustering
score = silhouette_score(
    scaled_data,
    df["cluster"]
)

print("\n=== CLUSTERING RESULTS ===")
print("Jumlah cluster:", model.n_clusters)
print(f"Silhouette Score: {score:.4f}")

print("\nJumlah data setiap cluster:")
print(df["cluster"].value_counts().sort_index())


# 6. Melihat komposisi spesies pada setiap cluster
print("\n=== CLUSTER COMPOSITION ===")
print(
    pd.crosstab(
        df["cluster"],
        df["actual_species"]
    )
)


# 7. Mengurangi dimensi menggunakan PCA
pca = PCA(n_components=2)
pca_data = pca.fit_transform(scaled_data)

df["PCA1"] = pca_data[:, 0]
df["PCA2"] = pca_data[:, 1]


# 8. Visualisasi hasil clustering
plt.figure(figsize=(9, 6))

scatter = plt.scatter(
    df["PCA1"],
    df["PCA2"],
    c=df["cluster"],
    cmap="viridis",
    s=50
)

plt.title("Iris Dataset - KMeans Clustering")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.colorbar(scatter, label="Cluster")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "output/iris_clustering.png",
    dpi=300
)

plt.close()


# 9. Menyimpan hasil analisis
df.to_csv(
    "output/iris_clustered_data.csv",
    index=False
)

print("\nAnalisis berhasil diselesaikan.")
print("Hasil tersimpan di folder output.")


# 10. Evaluasi jumlah cluster menggunakan Silhouette Score

print("\n=== CLUSTER NUMBER EVALUATION ===")

evaluation_results = []

for n_clusters in range(2, 7):

    kmeans = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    cluster_labels = kmeans.fit_predict(scaled_data)

    score = silhouette_score(
        scaled_data,
        cluster_labels
    )

    evaluation_results.append({
        "n_clusters": n_clusters,
        "silhouette_score": score
    })

    print(
        f"Clusters: {n_clusters} | "
        f"Silhouette Score: {score:.4f}"
    )


# 11. Menyimpan hasil evaluasi

evaluation_df = pd.DataFrame(evaluation_results)

evaluation_df.to_csv(
    "output/cluster_evaluation.csv",
    index=False
)


# 12. Menentukan jumlah cluster terbaik

best_result = evaluation_df.loc[
    evaluation_df["silhouette_score"].idxmax()
]

print("\n=== BEST CLUSTER RESULT ===")
print("Best number of clusters:", int(best_result["n_clusters"]))
print(
    "Best Silhouette Score:",
    round(best_result["silhouette_score"], 4)
)


# 13. Membuat grafik evaluasi

plt.figure(figsize=(9, 6))

plt.plot(
    evaluation_df["n_clusters"],
    evaluation_df["silhouette_score"],
    marker="o"
)

plt.title("K-Means Cluster Evaluation")
plt.xlabel("Number of Clusters")
plt.ylabel("Silhouette Score")
plt.xticks(range(2, 7))
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "output/cluster_evaluation.png",
    dpi=300
)

plt.close()

print("\nCluster evaluation completed.")
