import streamlit as st


def render():
    with st.expander("📖 Définitions"):
        st.markdown("""
- **Mood**: the closest mood target (distance on scaled valence, energy, danceability, acousticness, tempo).
- **Popularité moyenne**: mean of Spotify `popularity` (0-100), a proxy for demand, not real streams.
- **Mood à fort potentiel**: relative popularity minus relative catalogue share. Positive = demand above supply.
- **Cluster**: KMeans group (k=8) used by the Mood Mixer.
""")