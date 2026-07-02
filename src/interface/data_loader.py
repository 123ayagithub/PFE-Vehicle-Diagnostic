from pathlib import Path
import pandas as pd


DATASET_PATH = Path("data/processed/all_can_logs_clean.csv")


def load_dataset() -> pd.DataFrame:
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset introuvable : {DATASET_PATH}")

    df = pd.read_csv(DATASET_PATH)
    df["can_id"] = df["can_id"].astype(str).str.lower()
    return df