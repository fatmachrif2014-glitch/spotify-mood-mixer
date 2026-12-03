from pathlib import Path
import ast
import pandas as pd
from config import SAMPLE_SIZE

ROOT = Path(__file__).parent


def first_artist(x):
    try:
        return ast.literal_eval(x)[0]
    except Exception:
        return "Unknown"


def load_data():
    full = ROOT / "data" / "tracks.csv"
    sample = ROOT / "tracks_sample.csv"
    df = pd.read_csv(full if full.exists() else sample)

    df = df.dropna(subset=["name"]).drop_duplicates(subset="id")
    df = df[df["tempo"] > 0]
    df["year"] = pd.to_numeric(df["release_date"].astype(str).str[:4], errors="coerce")
    df = df[df["year"].between(1950, 2020)]
    df["year"] = df["year"].astype(int)
    df["duration_min"] = df["duration_ms"] / 60000
    df = df.sample(min(SAMPLE_SIZE, len(df)), random_state=42).reset_index(drop=True)
    df["main_artist"] = df["artists"].apply(first_artist)
    return df