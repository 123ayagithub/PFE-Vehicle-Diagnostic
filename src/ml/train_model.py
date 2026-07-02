from pathlib import Path
import sys
import joblib

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# Ajout de la racine du projet au chemin Python
CURRENT_FILE = Path(__file__).resolve()
ROOT_DIR = CURRENT_FILE.parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from src.ml.feature_engineering import build_feature_table


MODEL_DIR = Path("models/trained")
MODEL_PATH = MODEL_DIR / "isolation_forest.pkl"
SCALER_PATH = MODEL_DIR / "scaler.pkl"


def train_isolation_forest():
    feature_df = build_feature_table()

    if feature_df.empty:
        raise ValueError("Aucune feature disponible pour entraîner le modèle.")

    X = feature_df[[
        "frame_count",
        "mean_interval",
        "std_interval",
        "min_interval",
        "max_interval",
        "mean_signal_value",
        "std_signal_value",
        "min_signal_value",
        "max_signal_value",
        "signal_delta_mean",
        "signal_delta_max",
        "alert_count"
    ]].copy()

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = IsolationForest(
        n_estimators=100,
        contamination=0.1,
        random_state=42
    )
    model.fit(X_scaled)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)

    print("=== Modèle entraîné avec succès ===")
    print(f"Modèle sauvegardé : {MODEL_PATH}")
    print(f"Scaler sauvegardé : {SCALER_PATH}")


if __name__ == "__main__":
    train_isolation_forest()