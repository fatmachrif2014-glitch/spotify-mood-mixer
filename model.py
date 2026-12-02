import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from config import FEATURES, MOODS, N_CLUSTERS


def train(df):
    scaler = StandardScaler().fit(df[FEATURES])
    X = scaler.transform(df[FEATURES])
    km = KMeans(n_clusters=N_CLUSTERS, random_state=42, n_init=10).fit(X)
    df["cluster"] = km.labels_

    targets = pd.DataFrame(MOODS, index=FEATURES).T
    T = scaler.transform(targets[FEATURES])
    dist = ((X[:, None, :] - T[None, :, :]) ** 2).sum(axis=2)
    df["mood"] = np.array(list(MOODS))[dist.argmin(axis=1)]
    return df, scaler, km
    