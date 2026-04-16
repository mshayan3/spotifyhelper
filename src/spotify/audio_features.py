"""
Fetch and interpret Spotify audio features for tracks.
Useful for filtering by BPM, energy, danceability, etc.
"""

from __future__ import annotations

from typing import Any

import spotipy


FEATURE_KEYS = [
    "id", "danceability", "energy", "key", "loudness",
    "mode", "speechiness", "acousticness", "instrumentalness",
    "liveness", "valence", "tempo", "duration_ms", "time_signature",
]


def get_audio_features(
    sp: spotipy.Spotify, track_ids: list[str]
) -> list[dict[str, Any]]:
    """
    Return audio features for up to 100 tracks at a time.
    Batches automatically for larger lists.
    """
    features: list[dict[str, Any]] = []
    for i in range(0, len(track_ids), 100):
        batch = sp.audio_features(track_ids[i : i + 100]) or []
        features.extend([f for f in batch if f])  # spotipy returns None for missing
    return [{k: f[k] for k in FEATURE_KEYS if k in f} for f in features]


def filter_tracks_by_tempo(
    features: list[dict[str, Any]],
    min_bpm: float = 0,
    max_bpm: float = 300,
) -> list[str]:
    """Return track ids whose tempo falls within [min_bpm, max_bpm]."""
    return [
        f["id"] for f in features
        if min_bpm <= f.get("tempo", 0) <= max_bpm
    ]


def filter_tracks_by_energy(
    features: list[dict[str, Any]],
    min_energy: float = 0.0,
    max_energy: float = 1.0,
) -> list[str]:
    """Return track ids whose energy score falls within [min_energy, max_energy]."""
    return [
        f["id"] for f in features
        if min_energy <= f.get("energy", 0) <= max_energy
    ]
