FEATURES = ["valence", "energy", "danceability", "acousticness", "tempo"]
MOODS = {
    "📚 Study":     [0.4, 0.25, 0.4, 0.8, 90],
    "🏋️ Sport":     [0.7, 0.9, 0.7, 0.1, 140],
    "😢 Tristesse": [0.1, 0.25, 0.3, 0.7, 80],
    "🎉 Soirée":    [0.8, 0.85, 0.85, 0.1, 125],
    "😌 Chill":     [0.6, 0.35, 0.6, 0.6, 100],
}
N_CLUSTERS = 8
SAMPLE_SIZE = 100_000
MIN_POPULARITY = 30