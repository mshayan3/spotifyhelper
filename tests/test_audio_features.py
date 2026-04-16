"""
Unit tests for audio feature helpers.
"""

from src.spotify.audio_features import filter_tracks_by_tempo, filter_tracks_by_energy


SAMPLE_FEATURES = [
    {"id": "t1", "tempo": 95.0, "energy": 0.4},
    {"id": "t2", "tempo": 128.0, "energy": 0.85},
    {"id": "t3", "tempo": 160.0, "energy": 0.95},
]


def test_filter_by_tempo_range():
    result = filter_tracks_by_tempo(SAMPLE_FEATURES, min_bpm=100, max_bpm=150)
    assert result == ["t2"]


def test_filter_by_energy_range():
    result = filter_tracks_by_energy(SAMPLE_FEATURES, min_energy=0.8)
    assert set(result) == {"t2", "t3"}
