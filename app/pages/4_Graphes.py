from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

import streamlit as st
import plotly.express as px
from src.interface.source_selector import load_source
from src.interface.signal_builder import build_decoded_signals

st.title("Graphes de supervision")

try:
    # =========================
    # Choix de la source d'entrée
    # =========================
    mode = st.sidebar.selectbox(
        "Mode d'entrée",
        ["dataset", "simulateur"],
        key="graph_mode"
    )

    scenario = ""
    if mode == "simulateur":
        scenario = st.sidebar.selectbox(
            "Scénario simulé",
            ["missing_frame", "abnormal_frequency", "abrupt_torque", "combined"],
            key="graph_scenario"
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

    st.write(f"Nombre de signaux décodés : {len(decoded_df)}")

    # =========================
    # Graphes des signaux
    # =========================
    if decoded_df.empty:
        st.warning("Aucun signal décodé disponible.")
    else:
        signal_options = sorted(decoded_df["signal_name"].astype(str).unique().tolist())
        selected_signal = st.selectbox("Choisir un signal", signal_options)

        signal_df = decoded_df[decoded_df["signal_name"] == selected_signal].copy()

        fig = px.line(
            signal_df,
            x="timestamp",
            y="signal_value",
            color="source_file",
            title=f"{selected_signal} dans le temps"
        )
        st.plotly_chart(fig, use_container_width=True)

        # =========================
        # Fréquence des messages
        # =========================
        st.subheader("Fréquence des messages")
        freq_df = df["can_id"].value_counts().reset_index()
        freq_df.columns = ["can_id", "count"]

        fig2 = px.bar(
            freq_df.head(10),
            x="can_id",
            y="count",
            title="Top 10 des IDs les plus fréquents"
        )
        st.plotly_chart(fig2, use_container_width=True)

except Exception as e:
    st.error(f"Erreur dans la page Graphes : {e}")