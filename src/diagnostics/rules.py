import pandas as pd
from src.diagnostics.alerts import Alert


def detect_missing_frames(df: pd.DataFrame, can_id: str, message_name: str, factor: float = 3.0):
    alerts = []

    for source_file, group in df[df["can_id"] == can_id].groupby("source_file"):
        filtered = group.sort_values("timestamp").copy()
        filtered["interval"] = filtered["timestamp"].diff()

        mean_interval = filtered["interval"].dropna().mean()
        if pd.isna(mean_interval) or mean_interval == 0:
            continue

        threshold = mean_interval * factor

        for _, row in filtered.iterrows():
            if pd.notna(row["interval"]) and row["interval"] > threshold:
                alerts.append(Alert(
                    timestamp=row["timestamp"],
                    can_id=can_id,
                    message_name=message_name,
                    anomaly_type="missing_frame",
                    description=f"Intervalle anormalement grand détecté ({row['interval']:.3f})",
                    severity="warning",
                    source_file=source_file
                ))

    return alerts


def detect_abnormal_frequency(df: pd.DataFrame, can_id: str, message_name: str, tolerance: float = 1.0):
    alerts = []

    for source_file, group in df[df["can_id"] == can_id].groupby("source_file"):
        filtered = group.sort_values("timestamp").copy()
        filtered["interval"] = filtered["timestamp"].diff()

        mean_interval = filtered["interval"].dropna().mean()
        if pd.isna(mean_interval) or mean_interval == 0:
            continue

        lower_bound = mean_interval * (1 - tolerance)
        upper_bound = mean_interval * (1 + tolerance)

        for _, row in filtered.iterrows():
            if pd.notna(row["interval"]):
                if row["interval"] < lower_bound or row["interval"] > upper_bound:
                    alerts.append(Alert(
                        timestamp=row["timestamp"],
                        can_id=can_id,
                        message_name=message_name,
                        anomaly_type="abnormal_frequency",
                        description=f"Intervalle irrégulier détecté ({row['interval']:.3f})",
                        severity="info",
                        source_file=source_file
                    ))

    return alerts


def detect_out_of_range(decoded_df: pd.DataFrame, signal_name: str, min_value: float, max_value: float,
                        message_name: str, can_id: str):
    alerts = []

    filtered = decoded_df[decoded_df["signal_name"] == signal_name].copy()

    for _, row in filtered.iterrows():
        value = row["signal_value"]
        if value < min_value or value > max_value:
            alerts.append(Alert(
                timestamp=row["timestamp"],
                can_id=can_id,
                message_name=message_name,
                anomaly_type="value_out_of_range",
                description=f"{signal_name} hors plage : {value}",
                severity="warning",
                source_file=row.get("source_file", "")
            ))

    return alerts


def detect_abrupt_variation(decoded_df: pd.DataFrame, signal_name: str, max_delta: float,
                            message_name: str, can_id: str):
    alerts = []

    for source_file, group in decoded_df[decoded_df["signal_name"] == signal_name].groupby("source_file"):
        filtered = group.sort_values("timestamp").copy()
        filtered["delta"] = filtered["signal_value"].diff().abs()

        for _, row in filtered.iterrows():
            if pd.notna(row["delta"]) and row["delta"] > max_delta:
                alerts.append(Alert(
                    timestamp=row["timestamp"],
                    can_id=can_id,
                    message_name=message_name,
                    anomaly_type="abrupt_variation",
                    description=f"Variation brutale de {signal_name} : Δ={row['delta']}",
                    severity="critical",
                    source_file=source_file
                ))

    return alerts