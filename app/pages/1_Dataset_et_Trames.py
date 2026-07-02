from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

import streamlit as st
from src.interface.source_selector import load_source

st.title("Dataset et trames CAN")

# =========================
# Choix de la source d'entrée
# =========================
mode = st.sidebar.selectbox(
    "Mode d'entrée",
    ["dataset", "simulateur"],
    key="dataset_mode"
)

scenario = ""
if mode == "simulateur":
    scenario = st.sidebar.selectbox(
        "Scénario simulé",
        ["missing_frame", "abnormal_frequency", "abrupt_torque", "combined"],
        key="dataset_scenario"
    )

# =========================
# Chargement des données
# =========================
df = load_source(mode, scenario)

# =========================
# Informations générales
# =========================
st.subheader("Informations générales")
st.write(f"Mode sélectionné : {mode}")

if mode == "simulateur":
    st.write(f"Scénario simulé : {scenario}")

st.write(f"Nombre total de trames : {len(df)}")
st.write(f"Nombre d'IDs uniques : {df['can_id'].nunique()}")

if "source_file" in df.columns:
    st.write("Répartition par source :")
    source_counts = df["source_file"].value_counts().reset_index()
    source_counts.columns = ["source_file", "count"]
    st.dataframe(source_counts, use_container_width=True)

# =========================
# Filtre par ID
# =========================
selected_id = st.selectbox(
    "Filtrer par ID",
    options=["Tous"] + sorted(df["can_id"].astype(str).unique().tolist())
)

if selected_id != "Tous":
    filtered_df = df[df["can_id"] == selected_id].copy()
else:
    filtered_df = df.copy()

# =========================
# Tableau des trames
# =========================
st.subheader("Tableau des trames")
st.dataframe(filtered_df, use_container_width=True)