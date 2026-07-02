from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

import streamlit as st
from src.interface.source_selector import load_source
from src.interface.signal_builder import build_decoded_signals

st.title("Signaux décodés")

try:
    # =========================
    # Choix de la source d'entrée
    # =========================
    mode = st.sidebar.selectbox(
        "Mode d'entrée",
        ["dataset", "simulateur"],
        key="signals_mode"
    )

    scenario = ""
    if mode == "simulateur":
        scenario = st.sidebar.selectbox(
            "Scénario simulé",
            ["missing_frame", "abnormal_frequency", "abrupt_torque", "combined"],
            key="signals_scenario"
        )

    # =========================
    # Chargement des données
    # =========================
    df = load_source(mode, scenario)
    decoded_df = build_decoded_signals(df)

    # =========================
    # Informations générales
    # =========================
    st.subheader("Informations générales")
    st.write(f"Mode sélectionné : {mode}")

    if mode == "simulateur":
        st.write(f"Scénario simulé : {scenario}")

    st.write(f"Nombre de lignes du dataset : {len(df)}")
    st.write(f"Nombre de signaux décodés : {len(decoded_df)}")

    if "source_file" in decoded_df.columns and not decoded_df.empty:
        st.write("Répartition des signaux par source :")
        source_counts = decoded_df["source_file"].value_counts().reset_index()
        source_counts.columns = ["source_file", "count"]
        st.dataframe(source_counts, use_container_width=True)

    # =========================
    # Tableau des signaux décodés
    # =========================
    if decoded_df.empty:
        st.warning("Aucun signal décodé disponible.")
    else:
        selected_message = st.selectbox(
            "Filtrer par message",
            options=["Tous"] + sorted(decoded_df["message_name"].astype(str).unique().tolist())
        )

        selected_signal = st.selectbox(
            "Filtrer par signal",
            options=["Tous"] + sorted(decoded_df["signal_name"].astype(str).unique().tolist())
        )

        filtered_df = decoded_df.copy()

        if selected_message != "Tous":
            filtered_df = filtered_df[filtered_df["message_name"] == selected_message].copy()

        if selected_signal != "Tous":
            filtered_df = filtered_df[filtered_df["signal_name"] == selected_signal].copy()

        st.subheader("Tableau des signaux décodés")
        st.dataframe(filtered_df, use_container_width=True)

except Exception as e:
    st.error(f"Erreur dans la page Signaux décodés : {e}")