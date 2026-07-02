from pathlib import Path
import pandas as pd

from dbc_loader import load_dbc_file
from decoder import decode_frame_with_dbc, format_decoded_result


DATASET_PATH = Path("data/processed/all_can_logs_clean.csv")
DBC_PATH = Path("config/dbc/nissan_leaf/EV-can_ZE1.dbc")

SELECTED_IDS = [
    "0x000001cb",
    "0x0000011a",
    "0x00000120",
    "0x000001da",
    "0x000001d4",
]


def main():
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset introuvable : {DATASET_PATH}")

    print("=== Chargement du dataset ===")
    df = pd.read_csv(DATASET_PATH)

    df["can_id"] = df["can_id"].astype(str).str.lower()

    print("=== Chargement du DBC ===")
    dbc_db = load_dbc_file(DBC_PATH)

    filtered_df = df[df["can_id"].isin(SELECTED_IDS)].copy()

    print(f"Nombre total de trames filtrées : {len(filtered_df)}")

    if filtered_df.empty:
        print("Aucune trame correspondant aux IDs sélectionnés.")
        return

    print("\n=== Décodage de quelques trames ===")

    for _, row in filtered_df.head(15).iterrows():
        print("\n----------------------------------")
        print(f"Timestamp : {row['timestamp']}")
        print(f"CAN ID    : {row['can_id']}")
        print(f"DLC       : {row['dlc']}")
        print(f"Data      : {row['data']}")

        result = decode_frame_with_dbc(row["can_id"], row["data"], dbc_db)
        print(format_decoded_result(result))


if __name__ == "__main__":
    main()