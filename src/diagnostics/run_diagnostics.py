from pathlib import Path
import sys
import pandas as pd

# Ajout du dossier src au chemin Python
CURRENT_FILE = Path(__file__).resolve()
SRC_DIR = CURRENT_FILE.parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.append(str(SRC_DIR))

from decoding.dbc_loader import load_dbc_file
from decoding.decoder import decode_frame_with_dbc
from diagnostics.rules import (
    detect_missing_frames,
    detect_abnormal_frequency,
    detect_out_of_range,
    detect_abrupt_variation
)

DATASET_PATH = Path("data/processed/all_can_logs_clean.csv")
DBC_PATH = Path("config/dbc/nissan_leaf/EV-can_ZE1.dbc")

SELECTED_IDS = [
    "0x0000011a",
    "0x00000120",
    "0x000001da",
    "0x000001d4"
]


def build_decoded_signals_table(df: pd.DataFrame, dbc_db) -> pd.DataFrame:
    rows = []

    for _, row in df.iterrows():
        result = decode_frame_with_dbc(row["can_id"], row["data"], dbc_db)

        if result["decoded"]:
            for signal_name, signal_value in result["signals"].items():
                if isinstance(signal_value, (int, float)):
                    rows.append({
                        "timestamp": row["timestamp"],
                        "can_id": row["can_id"],
                        "message_name": result["message_name"],
                        "signal_name": signal_name,
                        "signal_value": signal_value,
                        "source_file": row.get("source_file", "")
                    })

    return pd.DataFrame(rows)


def main():
    print("=== Chargement dataset ===")
    df = pd.read_csv(DATASET_PATH)
    df["can_id"] = df["can_id"].astype(str).str.lower()

    filtered_df = df[df["can_id"].isin(SELECTED_IDS)].copy()

    print("=== Répartition par fichier source ===")
    print(filtered_df["source_file"].value_counts())

    print("=== Chargement DBC ===")
    dbc_db = load_dbc_file(DBC_PATH)

    print("=== Construction table signaux décodés ===")
    decoded_signals_df = build_decoded_signals_table(filtered_df, dbc_db)

    all_alerts = []

    temporal_map = {
        "0x0000011a": "x11A",
        "0x00000120": "x120",
        "0x000001da": "x1DA",
        "0x000001d4": "x1D4",
    }

    for can_id, message_name in temporal_map.items():
        all_alerts.extend(detect_missing_frames(filtered_df, can_id, message_name))
        all_alerts.extend(detect_abnormal_frequency(filtered_df, can_id, message_name))

    all_alerts.extend(
        detect_out_of_range(decoded_signals_df, "MG_InputVoltage", 0, 500, "x1DA", "0x000001da")
    )

    all_alerts.extend(
        detect_out_of_range(decoded_signals_df, "MG_OutputRevolution", -10000, 10000, "x1DA", "0x000001da")
    )

    all_alerts.extend(
        detect_out_of_range(decoded_signals_df, "MotorAmpTorqueRequest", -500, 500, "x1D4", "0x000001d4")
    )

    all_alerts.extend(
        detect_abrupt_variation(decoded_signals_df, "MG_OutputRevolution", 500, "x1DA", "0x000001da")
    )

    all_alerts.extend(
        detect_abrupt_variation(decoded_signals_df, "MotorAmpTorqueRequest", 50, "x1D4", "0x000001d4")
    )

    print("\n=== Alertes détectées ===")
    print(f"Nombre total d'alertes : {len(all_alerts)}")

    for alert in all_alerts[:20]:
        print(alert.to_dict())


if __name__ == "__main__":
    main()