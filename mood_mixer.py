import pandas as pd
import plotly.express as px
import streamlit as st
from config import FEATURES, MOODS, MIN_POPULARITY


def render(df, scaler, km):
    mood = st.selectbox("Quel mood ?", list(MOODS))
    energy = st.slider("Énergie", 0.0, 1.0, float(MOODS[mood][1]))
    n = st.slider("Nombre de titres", 5, 30, 15)

    target = MOODS[mood].copy()
    target[1] = energy
    t_scaled = scaler.transform(pd.DataFrame([target], columns=FEATURES))

    cluster_id = km.predict(t_scaled)[0]
    pool = df[(df["cluster"] == cluster_id) & (df["popularity"] >= MIN_POPULARITY)].copy()
    pool["dist"] = ((scaler.transform(pool[FEATURES]) - t_scaled) ** 2).sum(axis=1)
    playlist = pool.nsmallest(n, "dist")

    st.subheader("🎶 Playlist")
    st.dataframe(playlist[["name", "main_artist", "year", "popularity"]])

    avg = playlist[["valence", "energy", "danceability", "acousticness"]].mean()
    fig = px.line_polar(r=avg.values, theta=avg.index, line_close=True)
    fig.update_traces(fill="toself")
    st.plotly_chart(fig, use_container_width=True)
