from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

import streamlit as st
from src.interface.source_selector import load_source
from src.interface.diagnostic_loader import build_alerts

st.title("Diagnostic et alertes")

try:
    # =========================
    # Choix de la source d'entrée
    # =========================
    mode = st.sidebar.selectbox(
        "Mode d'entrée",
        ["dataset", "simulateur"],
        key="diag_mode"
    )

    scenario = ""
    if mode == "simulateur":
        scenario = st.sidebar.selectbox(
            "Scénario simulé",
            ["missing_frame", "abnormal_frequency", "abrupt_torque", "combined"],
            key="diag_scenario"
        )

    # =========================
    # Chargement des données
    # =========================
    df = load_source(mode, scenario)
    alerts_df = build_alerts(df)

    # =========================
    # Informations générales
    # =========================
    st.subheader("Résumé des alertes")
    st.write(f"Mode sélectionné : {mode}")

    if mode == "simulateur":
        st.write(f"Scénario simulé : {scenario}")

    st.write(f"Nombre total d'alertes : {len(alerts_df)}")

    # =========================
    # Tableau des alertes
    # =========================
    if alerts_df.empty:
        st.success("Aucune alerte détectée.")
    else:
        severity_filter = st.selectbox(
            "Filtrer par gravité",
            options=["Toutes"] + sorted(alerts_df["severity"].astype(str).unique().tolist())
        )

        anomaly_filter = st.selectbox(
            "Filtrer par type d'anomalie",
            options=["Toutes"] + sorted(alerts_df["anomaly_type"].astype(str).unique().tolist())
        )

        filtered_alerts = alerts_df.copy()

        if severity_filter != "Toutes":
            filtered_alerts = filtered_alerts[filtered_alerts["severity"] == severity_filter].copy()

        if anomaly_filter != "Toutes":
            filtered_alerts = filtered_alerts[filtered_alerts["anomaly_type"] == anomaly_filter].copy()

        st.subheader("Tableau des alertes")
        st.dataframe(filtered_alerts, use_container_width=True)

except Exception as e:
    st.error(f"Erreur dans la page Diagnostic : {e}")