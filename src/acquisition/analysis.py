import pandas as pd


def filter_by_id(df: pd.DataFrame, can_id: str) -> pd.DataFrame:
    """
    Retourne uniquement les trames correspondant à un identifiant CAN.
    """
    return df[df["can_id"] == can_id.lower()].copy()
def count_frames_by_id(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compte le nombre de trames par identifiant CAN.
    """
    summary = (
        df.groupby("can_id")
        .size()
        .reset_index(name="count")
        .sort_values(by="count", ascending=False)
    )
    return summary
def compute_intervals(df: pd.DataFrame, can_id: str) -> pd.DataFrame:
    """
    Calcule les intervalles de temps entre deux trames successives
    pour un identifiant CAN donné.
    """
    filtered = filter_by_id(df, can_id).sort_values(by="timestamp").copy()
    filtered["interval"] = filtered["timestamp"].diff()
    return filtered
def estimate_frequency(df: pd.DataFrame, can_id: str) -> float:
    """
    Estime la fréquence moyenne d'un identifiant CAN en Hz.
    """
    intervals_df = compute_intervals(df, can_id)
    mean_interval = intervals_df["interval"].dropna().mean()

    if mean_interval is None or mean_interval == 0:
        return 0.0

    return 1.0 / mean_interval