"""
Spotify client wrapper around spotipy.
Handles OAuth authentication and exposes a single authenticated `sp` instance.
"""

import spotipy
from spotipy.oauth2 import SpotifyOAuth

from config.settings import (
    SPOTIFY_CLIENT_ID,
    SPOTIFY_CLIENT_SECRET,
    SPOTIFY_REDIRECT_URI,
    SPOTIFY_SCOPES,
)


def get_spotify_client() -> spotipy.Spotify:
    """
    Return an authenticated Spotify client.

    On first run this opens the browser for the OAuth consent flow and
    caches the token in `.spotify_cache` for future runs.
    """
    auth_manager = SpotifyOAuth(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET,
        redirect_uri=SPOTIFY_REDIRECT_URI,
        scope=SPOTIFY_SCOPES,
        cache_path=".spotify_cache",
        open_browser=True,
    )
    return spotipy.Spotify(auth_manager=auth_manager)
