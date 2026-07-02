import pandas as pd
from pathlib import Path


def parse_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoie et structure le dataset pour l'exploitation logicielle.
    """
    parsed_df = df.copy()

    # Conversion des types
    parsed_df["timestamp"] = pd.to_numeric(parsed_df["timestamp"], errors="coerce")
    parsed_df["dlc"] = pd.to_numeric(parsed_df["dlc"], errors="coerce").astype("Int64")

    # Uniformisation de l'identifiant CAN
    parsed_df["can_id"] = parsed_df["can_id"].astype(str).str.lower()

    # Nettoyage des données
    parsed_df["data"] = parsed_df["data"].astype(str).str.strip()

    # Conversion en liste d’octets
    parsed_df["data_bytes"] = parsed_df["data"].apply(
        lambda x: x.split() if pd.notna(x) and x.strip() else []
    )

    # Suppression des lignes critiques invalides
    parsed_df = parsed_df.dropna(subset=["timestamp", "can_id", "dlc", "data"])

    return parsed_df


def display_parsed_sample(df: pd.DataFrame) -> None:
    """
    Affiche un aperçu structuré des données parsées.
    """
    print("\n=== Aperçu dataset parsé ===")
    print(df[["timestamp", "can_id", "dlc", "data", "data_bytes"]].head())


if __name__ == "__main__":
    dataset_path = Path("data/processed/all_can_logs_clean.csv")

    print("=== Chargement du dataset ===")
    df = pd.read_csv(dataset_path)

    print(f"Nombre de lignes avant parsing : {len(df)}")

    parsed_df = parse_dataset(df)

    print(f"Nombre de lignes après parsing : {len(parsed_df)}")

    print("\n=== Types des colonnes ===")
    print(parsed_df.dtypes)

    display_parsed_sample(parsed_df)