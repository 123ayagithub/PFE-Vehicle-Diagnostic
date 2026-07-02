from pathlib import Path
import pandas as pd


DATASET_PATH = Path("data/processed/all_can_logs_clean.csv")


def load_dataset(filepath: Path) -> pd.DataFrame:
    """
    Charge le dataset CAN nettoyé et vérifie la présence
    des colonnes essentielles.
    """
    if not filepath.exists():
        raise FileNotFoundError(f"Fichier introuvable : {filepath}")

    df = pd.read_csv(filepath)

    required_columns = ["timestamp", "can_id", "dlc", "data"]
    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        raise ValueError(f"Colonnes manquantes dans le dataset : {missing_columns}")

    return df


def display_basic_info(df: pd.DataFrame) -> None:
    """
    Affiche les informations de base du dataset.
    """
    print("=== Informations générales sur le dataset ===")
    print(f"Nombre total de trames : {len(df)}")
    print(f"Colonnes disponibles : {list(df.columns)}")
    print("\n=== Premières lignes ===")
    print(df[["timestamp", "can_id", "dlc", "data"]].head())


if __name__ == "__main__":
    dataset = load_dataset(DATASET_PATH)
    display_basic_info(dataset)