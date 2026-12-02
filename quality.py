import streamlit as st
from config import FEATURES


def render(df):
    with st.expander("✅ Data quality"):
        st.write("Doublons id :", int(df.duplicated("id").sum()))
        st.write("Valeurs manquantes :", int(df[FEATURES + ["name"]].isna().sum().sum()))
        st.write("Popularité entre 0 et 100 :", bool(df.popularity.between(0, 100).all()))
        st.write(f"Sous-ensemble : {len(df):,} titres (random_state=42)")