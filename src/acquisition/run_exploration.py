from pathlib import Path

from reader import load_dataset, display_basic_info
from parser import parse_dataset, display_parsed_sample
from analysis import count_frames_by_id, filter_by_id, compute_intervals, estimate_frequency


DATASET_PATH = Path("data/processed/all_can_logs_clean.csv")

SELECTED_IDS = [
    "0x000001cb",
    "0x0000011a",
    "0x00000120",
    "0x000001da",
    "0x000001d4",
]


def main():
    # Lecture
    df = load_dataset(DATASET_PATH)
    display_basic_info(df)

    # Parsing / structuration
    parsed_df = parse_dataset(df)
    display_parsed_sample(parsed_df)

    # Résumé global
    print("\n=== Top 10 IDs les plus fréquents ===")
    print(count_frames_by_id(parsed_df).head(10))

    # Analyse sur les IDs retenus
    for can_id in SELECTED_IDS:
        print(f"\n=== Analyse de {can_id} ===")
        filtered = filter_by_id(parsed_df, can_id)
        print(f"Nombre de trames : {len(filtered)}")

        intervals_df = compute_intervals(parsed_df, can_id)
        mean_interval = intervals_df["interval"].dropna().mean()
        freq = estimate_frequency(parsed_df, can_id)

        print(f"Intervalle moyen : {mean_interval}")
        print(f"Fréquence estimée : {freq:.3f} Hz")
        print(filtered[["timestamp", "can_id", "dlc", "data"]].head())


if __name__ == "__main__":
    main()