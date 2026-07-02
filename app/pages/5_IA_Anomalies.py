from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

import streamlit as st
from src.interface.source_selector import load_source
from src.ml.predict_anomaly import score_anomalies

st.title("Détection d'anomalies par IA")

try:
    # =========================
    # Choix de la source d'entrée
    # =========================
    mode = st.sidebar.selectbox(
        "Mode d'entrée",
        ["dataset", "simulateur"],
        key="ia_mode"
    )

    scenario = ""
    if mode == "simulateur":
        scenario = st.sidebar.selectbox(
            "Scénario simulé",
            ["missing_frame", "abnormal_frequency", "abrupt_torque", "combined"],
            key="ia_scenario"
        )

    # =========================
    # Chargement des données
    # =========================
    df = load_source(mode, scenario)

    # =========================
    # Calcul des résultats IA
    # =========================
    scored_df = score_anomalies(df)

    st.subheader("Résumé des résultats IA")
    st.write(f"Mode sélectionné : {mode}")

    if mode == "simulateur":
        st.write(f"Scénario simulé : {scenario}")

    if scored_df.empty:
        st.warning("Aucun résultat IA disponible.")
    else:
        st.write(f"Nombre total d'observations : {len(scored_df)}")
        st.write(f"Nombre d'observations anormales : {(scored_df['anomaly_status'] == 'anormal').sum()}")
        st.write(f"Nombre d'observations normales : {(scored_df['anomaly_status'] == 'normal').sum()}")

        status_filter = st.selectbox(
            "Filtrer par statut IA",
            options=["Tous", "normal", "anormal"]
        )

        signal_filter = st.selectbox(
            "Filtrer par signal",
            options=["Tous"] + sorted(scored_df["signal_name"].astype(str).unique().tolist())
        )

        filtered_df = scored_df.copy()

        if status_filter != "Tous":
            filtered_df = filtered_df[filtered_df["anomaly_status"] == status_filter].copy()

        if signal_filter != "Tous":
            filtered_df = filtered_df[filtered_df["signal_name"] == signal_filter].copy()

        st.subheader("Résultats détaillés")
        st.dataframe(filtered_df, use_container_width=True)

except Exception as e:
    st.error(f"Erreur dans la page IA : {e}")