import pandas as pd
from src.simulation.simulator import generate_normal_frames


def scenario_missing_frame() -> pd.DataFrame:
    df = generate_normal_frames(num_cycles=100)
    mask = ~((df["can_id"] == "0x000001da") & (df.index % 20 == 0))
    df = df[mask].copy()
    df["label"] = "scenario_missing_frame"
    return df


def scenario_abnormal_frequency() -> pd.DataFrame:
    df = generate_normal_frames(num_cycles=100).copy()

    idx = df[df["can_id"] == "0x0000011a"].index[:10]
    df.loc[idx, "timestamp"] = df.loc[idx, "timestamp"] + 50

    df = df.sort_values("timestamp").reset_index(drop=True)
    df["label"] = "scenario_abnormal_frequency"
    return df


def scenario_abrupt_torque_variation() -> pd.DataFrame:
    df = generate_normal_frames(num_cycles=100).copy()

    idx = df[df["can_id"] == "0x000001d4"].index[10:15]
    df.loc[idx, "data"] = "ff ff 15 90 c7 44 81 1a"

    df["label"] = "scenario_abrupt_torque_variation"
    return df


def scenario_combined() -> pd.DataFrame:
    df = generate_normal_frames(num_cycles=100).copy()

    df = df[~((df["can_id"] == "0x000001da") & (df.index % 25 == 0))].copy()

    idx1 = df[df["can_id"] == "0x0000011a"].index[:8]
    df.loc[idx1, "timestamp"] = df.loc[idx1, "timestamp"] + 40

    idx2 = df[df["can_id"] == "0x000001d4"].index[10:13]
    df.loc[idx2, "data"] = "ff ff 15 90 c7 44 81 1a"

    df = df.sort_values("timestamp").reset_index(drop=True)
    df["label"] = "scenario_combined"
    return df