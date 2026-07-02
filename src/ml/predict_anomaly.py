from pathlib import Path
import joblib
import pandas as pd

from src.ml.feature_engineering import build_feature_table_from_df


MODEL_PATH = Path("models/trained/isolation_forest.pkl")
SCALER_PATH = Path("models/trained/scaler.pkl")


def score_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    feature_df = build_feature_table_from_df(df)

    if feature_df.empty:
        return pd.DataFrame()

    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)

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

    X_scaled = scaler.transform(X)

    feature_df["anomaly_label"] = model.predict(X_scaled)
    feature_df["anomaly_score"] = model.decision_function(X_scaled)

    feature_df["anomaly_status"] = feature_df["anomaly_label"].apply(
        lambda x: "anormal" if x == -1 else "normal"
    )

    return feature_df


if __name__ == "__main__":
    from src.interface.data_loader import load_dataset

    df = load_dataset()
    scored_df = score_anomalies(df)

    print("=== Résultats IA ===")
    print(scored_df[[
        "source_file", "can_id", "message_name", "signal_name",
        "anomaly_status", "anomaly_score"
    ]].head(20))