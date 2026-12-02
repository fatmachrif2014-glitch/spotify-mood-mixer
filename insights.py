import plotly.express as px
import streamlit as st
from config import MOODS
import quality
import definitions


def render(df):
    st.header("Which moods should the platform focus on?")

    ms = df.groupby("mood").agg(
        titres=("name", "count"),
        popularité=("popularity", "mean"),
    ).reset_index()
    ms["part_catalogue"] = ms.titres / ms.titres.sum()
    ms["gap"] = (ms.popularité / ms.popularité.mean()
                 - ms.part_catalogue / ms.part_catalogue.mean())
    best = ms.nlargest(1, "popularité").iloc[0]
    gap = ms.nlargest(1, "gap").iloc[0]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Titres analysés", f"{len(df):,}")
    c2.metric("Popularité moyenne", f"{df.popularity.mean():.1f}")
    c3.metric("Mood le plus populaire", best.mood)
    c4.metric("Mood à fort potentiel", gap.mood)

    a, b = st.columns(2)
    a.plotly_chart(px.bar(ms, x="mood", y="titres", title="Offre : titres par mood"),
                   use_container_width=True)
    b.plotly_chart(px.bar(ms, x="mood", y="popularité", title="Demande : popularité moyenne"),
                   use_container_width=True)

    by_year = df.groupby(["year", "mood"]).popularity.mean().reset_index()
    st.plotly_chart(px.line(by_year, x="year", y="popularity", color="mood",
                            title="Évolution de la popularité par mood"),
                    use_container_width=True)

    st.warning(f"🎯 **Decision to investigate**: **{gap.mood}** has high popularity "
               "relative to its share of the catalogue. Correlation ≠ causation.")

    m = st.selectbox("Top artistes pour le mood :", list(MOODS), key="top")
    top = (df[df.mood == m].groupby("main_artist")
           .agg(titres=("name", "count"), popularité=("popularity", "mean"))
           .query("titres >= 5").nlargest(10, "popularité"))
    st.dataframe(top)

    quality.render(df)
    definitions.render()