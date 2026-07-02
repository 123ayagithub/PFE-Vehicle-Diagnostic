import streamlit as st

st.set_page_config(
    page_title="CAN Diagnostic Platform",
    page_icon="🚗",
    layout="wide"
)

st.title("Plateforme intelligente de diagnostic CAN")
st.markdown("""
Cette plateforme permet de :
- charger le dataset CAN réel,
- explorer les trames,
- afficher les signaux décodés,
- visualiser les anomalies détectées,
- suivre les graphes de signaux et de fréquence.
""")

st.info("Utilise le menu de gauche pour naviguer entre les pages.")