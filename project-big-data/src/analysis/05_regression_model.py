from pathlib import Path
import json

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ============================================================
# 1. KONFIGURASI
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_ROOT / "data" / "processed" / "wdi_cleaned.csv"

TABLE_DIR = PROJECT_ROOT / "results" / "tables"
FIGURE_DIR = PROJECT_ROOT / "results" / "figures"

TABLE_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

RANDOM_SEED = 42

FEATURES = [
    "GDP_per_Capita",
    "Unemployment",
    "Internet_Users",
    "Population",
    "FDI"
]

TARGET = "GDP_Growth"

TRAIN_YEARS = list(range(2016, 2021))
VALIDATION_YEARS = [2021, 2022]
TEST_YEARS = [2023, 2024]


# ============================================================
# 2. MEMBACA DAN MEMBENTUK DATASET
# ============================================================

print("Membaca dataset...")

df = pd.read_csv(DATA_PATH)

df["date"] = pd.to_numeric(df["date"], errors="coerce")
df = df.dropna(subset=["date"])
df["date"] = df["date"].astype(int)

df = df.sort_values(
    ["countryiso3code", "date"]
).reset_index(drop=True)

# Memastikan data tahun sebelumnya benar-benar berurutan.
df["previous_year"] = (
    df.groupby("countryiso3code")["date"].shift(1)
)

# Membentuk fitur dari data tahun sebelumnya.
for feature in FEATURES:
    df[f"{feature}_lag1"] = (
        df.groupby("countryiso3code")[feature].shift(1)
    )

df["previous_year"] = df["previous_year"].fillna(-999)

# Hanya menggunakan pasangan tahun yang berurutan.
df = df[
    df["date"] == df["previous_year"] + 1
].copy()

df["year"] = df["date"].astype(int)

LAG_FEATURES = [f"{feature}_lag1" for feature in FEATURES]

# Target harus tersedia.
df = df.dropna(subset=[TARGET])

# Menghapus nilai target yang tidak valid.
df = df[np.isfinite(df[TARGET])].copy()

# Menghapus nilai tak hingga pada fitur agar bisa diproses.
df[LAG_FEATURES] = df[LAG_FEATURES].replace(
    [np.inf, -np.inf], np.nan
)

print(f"Jumlah observasi: {len(df)}")
print(f"Jumlah negara: {df['countryiso3code'].nunique()}")
print(
    f"Rentang tahun target: "
    f"{df['year'].min()} - {df['year'].max()}"
)


# ============================================================
# 3. MEMBAGI DATA TRAINING, VALIDATION, DAN TESTING
# ============================================================

train = df[df["year"].isin(TRAIN_YEARS)].copy()
validation = df[df["year"].isin(VALIDATION_YEARS)].copy()
test = df[df["year"].isin(TEST_YEARS)].copy()

if train.empty or validation.empty or test.empty:
    raise ValueError(
        "Salah satu pembagian data kosong. "
        "Periksa kembali ketersediaan tahun pada dataset."
    )

X_train = train[LAG_FEATURES]
y_train = train[TARGET]

X_validation = validation[LAG_FEATURES]
y_validation = validation[TARGET]

X_test = test[LAG_FEATURES]
y_test = test[TARGET]

print("\nPembagian data:")
print(f"Training   : {len(train)} observasi")
print(f"Validation : {len(validation)} observasi")
print(f"Testing    : {len(test)} observasi")


# ============================================================
# 4. FUNGSI EVALUASI
# ============================================================

def evaluate_model(y_true, y_pred):
    return {
        "MAE": mean_absolute_error(y_true, y_pred),
        "RMSE": np.sqrt(mean_squared_error(y_true, y_pred)),
        "R2": r2_score(y_true, y_pred)
    }


# ============================================================
# 5. BASELINE
# ============================================================

print("\nMengevaluasi baseline...")

baseline_value = y_train.median()

baseline_validation_pred = np.full(
    len(y_validation), baseline_value
)

baseline_validation_metrics = evaluate_model(
    y_validation,
    baseline_validation_pred
)


# ============================================================
# 6. MEMBANGUN MODEL
# ============================================================

linear_model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("model", LinearRegression())
])

random_forest_model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("model", RandomForestRegressor(
        n_estimators=300,
        max_depth=6,
        min_samples_leaf=5,
        random_state=RANDOM_SEED,
        n_jobs=-1
    ))
])

models = {
    "Linear Regression": linear_model,
    "Random Forest": random_forest_model
}


# ============================================================
# 7. TRAINING DAN EVALUASI VALIDATION
# ============================================================

print("\nMelatih model dan mengevaluasi validation...")

validation_results = []

validation_results.append({
    "Model": "Baseline",
    **baseline_validation_metrics
})

for model_name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_validation)

    metrics = evaluate_model(
        y_validation,
        predictions
    )

    validation_results.append({
        "Model": model_name,
        **metrics
    })

validation_df = pd.DataFrame(validation_results)

validation_df.to_csv(
    TABLE_DIR / "model_validation_metrics.csv",
    index=False
)

print("\nHasil validation:")
print(validation_df.to_string(index=False))



# ============================================================
# 8. MEMILIH MODEL TERBAIK
# ============================================================

# Memilih model ML berdasarkan MAE validation terendah.
best_model_name = (
    validation_df[
        validation_df["Model"] != "Baseline"
    ]
    .sort_values("MAE")
    .iloc[0]["Model"]
)

best_model_mae = validation_df.loc[
    validation_df["Model"] == best_model_name,
    "MAE"
].iloc[0]

baseline_mae = validation_df.loc[
    validation_df["Model"] == "Baseline",
    "MAE"
].iloc[0]

print(f"\nModel ML terbaik: {best_model_name}")
print(f"MAE model ML     : {best_model_mae:.4f}")
print(f"MAE baseline     : {baseline_mae:.4f}")

if best_model_mae < baseline_mae:
    print("Hasil: Model ML berhasil mengungguli baseline.")
else:
    print("Hasil: Model ML belum mampu mengungguli baseline.")


# ============================================================
# 9. REFIT MODEL DENGAN TRAINING + VALIDATION
# ============================================================

train_validation = pd.concat(
    [train, validation],
    ignore_index=True
)

X_train_validation = train_validation[LAG_FEATURES]
y_train_validation = train_validation[TARGET]

final_model = models[best_model_name]

final_model.fit(
    X_train_validation,
    y_train_validation
)


# ============================================================
# 10. EVALUASI FINAL PADA TESTING
# ============================================================

print("\nMengevaluasi model pada testing...")

test_predictions = final_model.predict(X_test)

baseline_test_predictions = np.full(
    len(y_test),
    y_train_validation.median()
)

test_results = [
    {
        "Model": "Baseline",
        **evaluate_model(y_test, baseline_test_predictions)
    },
    {
        "Model": best_model_name,
        **evaluate_model(y_test, test_predictions)
    }
]

test_metrics_df = pd.DataFrame(test_results)

test_metrics_df.to_csv(
    TABLE_DIR / "model_test_metrics.csv",
    index=False
)

print("\nHasil testing:")
print(test_metrics_df.to_string(index=False))


# ============================================================
# 11. MENYIMPAN HASIL PREDIKSI DAN RESIDUAL
# ============================================================

predictions_df = test[
    ["country", "countryiso3code", "year", TARGET]
].copy()

predictions_df = predictions_df.rename(
    columns={TARGET: "Actual"}
)

predictions_df["Predicted"] = test_predictions

predictions_df["Residual"] = (
    predictions_df["Actual"] -
    predictions_df["Predicted"]
)

predictions_df["Absolute_Error"] = (
    predictions_df["Residual"].abs()
)

predictions_df["Model"] = best_model_name

predictions_df.to_csv(
    TABLE_DIR / "model_test_predictions.csv",
    index=False
)


# ============================================================
# 12. ANALISIS ERROR
# ============================================================

residual_summary = predictions_df[
    ["Residual", "Absolute_Error"]
].describe()

residual_summary.to_csv(
    TABLE_DIR / "residual_summary.csv"
)

error_by_year = (
    predictions_df
    .groupby("year")
    .agg(
        MAE=("Absolute_Error", "mean"),
        Mean_Residual=("Residual", "mean"),
        Observations=("Residual", "count")
    )
    .reset_index()
)

error_by_year.to_csv(
    TABLE_DIR / "error_by_year.csv",
    index=False
)


# ============================================================
# 13. VISUALISASI
# ============================================================

# Grafik 1: Aktual vs Prediksi
plt.figure(figsize=(8, 6))

plt.scatter(
    predictions_df["Actual"],
    predictions_df["Predicted"],
    alpha=0.5
)

minimum = min(
    predictions_df["Actual"].min(),
    predictions_df["Predicted"].min()
)

maximum = max(
    predictions_df["Actual"].max(),
    predictions_df["Predicted"].max()
)

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--"
)

plt.xlabel("GDP Growth Aktual (%)")
plt.ylabel("GDP Growth Prediksi (%)")
plt.title("Aktual vs Prediksi GDP Growth")
plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "11_actual_vs_predicted.png",
    dpi=300
)

plt.close()


# Grafik 2: Distribusi residual
plt.figure(figsize=(8, 6))

plt.hist(
    predictions_df["Residual"],
    bins=30,
    edgecolor="black"
)

plt.xlabel("Residual")
plt.ylabel("Frekuensi")
plt.title("Distribusi Residual Model")

plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "12_residual_distribution.png",
    dpi=300
)

plt.close()


# Grafik 3: Residual vs Prediksi
plt.figure(figsize=(8, 6))

plt.scatter(
    predictions_df["Predicted"],
    predictions_df["Residual"],
    alpha=0.5
)

plt.axhline(0, linestyle="--")

plt.xlabel("GDP Growth Prediksi (%)")
plt.ylabel("Residual")
plt.title("Residual vs Prediksi")

plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "13_residual_vs_predicted.png",
    dpi=300
)

plt.close()


# Grafik 4: MAE per tahun
plt.figure(figsize=(8, 6))

plt.bar(
    error_by_year["year"].astype(str),
    error_by_year["MAE"]
)

plt.xlabel("Tahun")
plt.ylabel("Mean Absolute Error")
plt.title("Kesalahan Prediksi Berdasarkan Tahun")

plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "14_error_by_year.png",
    dpi=300
)

plt.close()


# ============================================================
# 14. MENYIMPAN CATATAN EKSPERIMEN
# ============================================================

experiment_dir = (
    PROJECT_ROOT / "docs" / "milestones" / "tugas-3"
)

experiment_dir.mkdir(
    parents=True,
    exist_ok=True
)

experiment_notes = {
    "project": "Analisis Faktor-Faktor yang Berhubungan dengan Pertumbuhan Ekonomi Negara",
    "method": "Regression",
    "target": TARGET,
    "features": LAG_FEATURES,
    "feature_source": "Data indikator tahun sebelumnya",
    "training_years": TRAIN_YEARS,
    "validation_years": VALIDATION_YEARS,
    "testing_years": TEST_YEARS,
    "baseline": "Median GDP Growth dari data training",
    "models_compared": [
        "Linear Regression",
        "Random Forest"
    ],
    "selected_model": best_model_name,
    "random_seed": RANDOM_SEED,
    "random_forest_parameters": {
        "n_estimators": 300,
        "max_depth": 6,
        "min_samples_leaf": 5,
        "random_state": RANDOM_SEED
    },
    "evaluation_unit": "Country-year observation",
    "selection_metric": "MAE validation",
    "final_metrics": test_results,
    "data_source": "data/processed/wdi_cleaned.csv"
}

with open(
    experiment_dir / "experiment_notes.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(
        experiment_notes,
        file,
        indent=4,
        ensure_ascii=False
    )


# ============================================================
# 15. SELESAI
# ============================================================

print("\n======================================")
print("ANALISIS REGRESI TUGAS 3 SELESAI")
print("======================================")

print(f"Model terbaik: {best_model_name}")

print("\nFile tabel tersimpan di:")
print(TABLE_DIR)

print("\nGrafik tersimpan di:")
print(FIGURE_DIR)

print("\nCatatan eksperimen tersimpan di:")
print(experiment_dir)
