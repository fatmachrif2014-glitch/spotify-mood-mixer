import streamlit as st
from data_loader import load_data
from model import train
import mood_mixer
import insights

st.set_page_config(page_title="SoundLab", page_icon="🎧", layout="wide")


@st.cache_resource
def prepare():
    return train(load_data())


df, scaler, km = prepare()

st.title("🎧 SoundLab")
tab1, tab2 = st.tabs(["🎭 Mood Mixer", "📊 Insights BI"])
with tab1:
    mood_mixer.render(df, scaler, km)
with tab2:
    insights.render(df)
