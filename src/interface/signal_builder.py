from pathlib import Path
import pandas as pd

from src.decoding.dbc_loader import load_dbc_file
from src.decoding.decoder import decode_frame_with_dbc


DBC_PATH = Path("config/dbc/nissan_leaf/EV-can_ZE1.dbc")


def build_decoded_signals(df: pd.DataFrame) -> pd.DataFrame:
    dbc_db = load_dbc_file(DBC_PATH)

    rows = []

    for _, row in df.iterrows():
        try:
            result = decode_frame_with_dbc(row["can_id"], row["data"], dbc_db)

            if result["decoded"]:
                for signal_name, signal_value in result["signals"].items():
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