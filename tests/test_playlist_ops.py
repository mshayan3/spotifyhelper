"""
Unit tests for playlist operations (mocked Spotify client).
"""

from unittest.mock import MagicMock, patch
import pytest

from src.spotify.playlist_ops import (
    get_user_playlists,
    search_tracks,
    create_playlist,
)


@pytest.fixture
def mock_sp():
    return MagicMock()


def test_get_user_playlists_returns_list(mock_sp):
    mock_sp.current_user_playlists.return_value = {
        "items": [
            {"id": "abc123", "name": "My Playlist", "tracks": {"total": 10}}
        ],
        "next": None,
    }
    result = get_user_playlists(mock_sp)
    assert len(result) == 1
    assert result[0]["name"] == "My Playlist"


def test_search_tracks_returns_list(mock_sp):
    mock_sp.search.return_value = {
        "tracks": {
            "items": [
                {
                    "id": "t1",
                    "uri": "spotify:track:t1",
                    "name": "Song A",
                    "artists": [{"name": "Artist X"}],
                    "album": {"name": "Album Y"},
                    "popularity": 80,
                }
            ]
        }
    }
    result = search_tracks(mock_sp, query="Artist X", limit=1)
    assert result[0]["name"] == "Song A"


def test_create_playlist(mock_sp):
    mock_sp.current_user.return_value = {"id": "user1"}
    mock_sp.user_playlist_create.return_value = {"id": "pl1", "name": "New Playlist"}
    result = create_playlist(mock_sp, name="New Playlist")
    assert result["id"] == "pl1"
