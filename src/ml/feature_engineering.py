from pathlib import Path
import sys
import pandas as pd

CURRENT_FILE = Path(__file__).resolve()
SRC_DIR = CURRENT_FILE.parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.append(str(SRC_DIR))

from src.interface.signal_builder import build_decoded_signals
from src.interface.diagnostic_loader import build_alerts


def build_feature_table_from_df(df: pd.DataFrame) -> pd.DataFrame:
    decoded_df = build_decoded_signals(df)
    alerts_df = build_alerts(df)

    if decoded_df.empty:
        return pd.DataFrame()

    # =========================
    # Garder uniquement les signaux numériques pour l’IA
    # =========================
    decoded_df = decoded_df.copy()
    decoded_df["signal_value_numeric"] = pd.to_numeric(decoded_df["signal_value"], errors="coerce")
    decoded_df = decoded_df.dropna(subset=["signal_value_numeric"]).copy()

    if decoded_df.empty:
        return pd.DataFrame()

    rows = []

    grouped = decoded_df.groupby(["source_file", "can_id", "message_name", "signal_name"])

    for (source_file, can_id, message_name, signal_name), group in grouped:
        group = group.sort_values("timestamp").copy()

        # Utiliser uniquement la colonne numérique
        group["delta"] = group["signal_value_numeric"].diff().abs()
        group["interval"] = group["timestamp"].diff()

        alert_count = 0
        if not alerts_df.empty:
            alert_count = len(
                alerts_df[
                    (alerts_df["source_file"] == source_file) &
                    (alerts_df["can_id"] == can_id) &
                    (alerts_df["message_name"] == message_name)
                ]
            )

        rows.append({
            "source_file": source_file,
            "can_id": can_id,
            "message_name": message_name,
            "signal_name": signal_name,
            "frame_count": len(group),
            "mean_interval": group["interval"].dropna().mean(),
            "std_interval": group["interval"].dropna().std(),
            "min_interval": group["interval"].dropna().min(),
            "max_interval": group["interval"].dropna().max(),
            "mean_signal_value": group["signal_value_numeric"].mean(),
            "std_signal_value": group["signal_value_numeric"].std(),
            "min_signal_value": group["signal_value_numeric"].min(),
            "max_signal_value": group["signal_value_numeric"].max(),
            "signal_delta_mean": group["delta"].dropna().mean(),
            "signal_delta_max": group["delta"].dropna().max(),
            "alert_count": alert_count
        })

    feature_df = pd.DataFrame(rows)

    if feature_df.empty:
        return pd.DataFrame()

    numeric_cols = [
        "frame_count",
        "mean_interval", "std_interval", "min_interval", "max_interval",
        "mean_signal_value", "std_signal_value", "min_signal_value", "max_signal_value",
        "signal_delta_mean", "signal_delta_max",
        "alert_count"
    ]

    for col in numeric_cols:
        feature_df[col] = pd.to_numeric(feature_df[col], errors="coerce")

    feature_df = feature_df.fillna(0)

    return feature_df


if __name__ == "__main__":
    from src.interface.data_loader import load_dataset

    df = load_dataset()
    features = build_feature_table_from_df(df)

    print("=== Table de features ===")
    print(features.head())
    print(f"Nombre total de lignes : {len(features)}")