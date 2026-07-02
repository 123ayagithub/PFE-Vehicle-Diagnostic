from pathlib import Path
import pandas as pd

from src.decoding.dbc_loader import load_dbc_file
from src.decoding.decoder import decode_frame_with_dbc
from src.diagnostics.rules import (
    detect_missing_frames,
    detect_abnormal_frequency,
    detect_out_of_range,
    detect_abrupt_variation,
)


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
        try:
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
        except Exception:
            continue

    return pd.DataFrame(rows)


def build_alerts(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["can_id"] = df["can_id"].astype(str).str.lower()
    filtered_df = df[df["can_id"].isin(SELECTED_IDS)].copy()

    dbc_db = load_dbc_file(DBC_PATH)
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

    if not all_alerts:
        return pd.DataFrame(columns=[
            "timestamp", "can_id", "message_name", "anomaly_type",
            "description", "severity", "source_file"
        ])

    return pd.DataFrame([a.to_dict() for a in all_alerts])