"""
High-level playlist operations built on top of the Spotify client.
Each function maps closely to a tool the agent can call.
"""

from __future__ import annotations

from typing import Any

import spotipy


# ── Read ──────────────────────────────────────────────────────────────────────

def get_user_playlists(sp: spotipy.Spotify) -> list[dict[str, Any]]:
    """Return all playlists owned or followed by the current user."""
    results, playlists = sp.current_user_playlists(), []
    while results:
        for item in results["items"]:
            playlists.append({"id": item["id"], "name": item["name"], "total": item["tracks"]["total"]})
        results = sp.next(results) if results["next"] else None
    return playlists


def get_playlist_tracks(sp: spotipy.Spotify, playlist_id: str) -> list[dict[str, Any]]:
    """Return all tracks in a playlist."""
    results = sp.playlist_tracks(playlist_id)
    tracks = []
    while results:
        for item in results["items"]:
            track = item.get("track")
            if track:
                tracks.append({
                    "id": track["id"],
                    "uri": track["uri"],
                    "name": track["name"],
                    "artists": [a["name"] for a in track["artists"]],
                    "album": track["album"]["name"],
                    "duration_ms": track["duration_ms"],
                    "popularity": track["popularity"],
                })
        results = sp.next(results) if results["next"] else None
    return tracks


def search_tracks(
    sp: spotipy.Spotify,
    query: str,
    limit: int = 10,
) -> list[dict[str, Any]]:
    """Search Spotify for tracks matching `query`."""
    results = sp.search(q=query, type="track", limit=limit)
    tracks = []
    for item in results["tracks"]["items"]:
        tracks.append({
            "id": item["id"],
            "uri": item["uri"],
            "name": item["name"],
            "artists": [a["name"] for a in item["artists"]],
            "album": item["album"]["name"],
            "popularity": item["popularity"],
        })
    return tracks


# ── Write ─────────────────────────────────────────────────────────────────────

def create_playlist(
    sp: spotipy.Spotify,
    name: str,
    description: str = "",
    public: bool = False,
) -> dict[str, Any]:
    """Create a new playlist and return its id and name."""
    user_id = sp.current_user()["id"]
    playlist = sp.user_playlist_create(
        user=user_id, name=name, public=public, description=description
    )
    return {"id": playlist["id"], "name": playlist["name"]}


def add_tracks_to_playlist(
    sp: spotipy.Spotify,
    playlist_id: str,
    track_uris: list[str],
) -> None:
    """Add tracks (by URI) to an existing playlist, in batches of 100."""
    for i in range(0, len(track_uris), 100):
        sp.playlist_add_items(playlist_id, track_uris[i : i + 100])


def remove_tracks_from_playlist(
    sp: spotipy.Spotify,
    playlist_id: str,
    track_uris: list[str],
) -> None:
    """Remove tracks (by URI) from a playlist, in batches of 100."""
    for i in range(0, len(track_uris), 100):
        sp.playlist_remove_all_occurrences_of_items(playlist_id, track_uris[i : i + 100])


def rename_playlist(
    sp: spotipy.Spotify,
    playlist_id: str,
    new_name: str,
    new_description: str | None = None,
) -> None:
    """Rename a playlist and optionally update its description."""
    kwargs: dict[str, Any] = {"name": new_name}
    if new_description is not None:
        kwargs["description"] = new_description
    sp.playlist_change_details(playlist_id, **kwargs)


def reorder_playlist_tracks(
    sp: spotipy.Spotify,
    playlist_id: str,
    range_start: int,
    insert_before: int,
    range_length: int = 1,
) -> None:
    """Move `range_length` tracks starting at `range_start` to `insert_before`."""
    sp.playlist_reorder_items(
        playlist_id,
        range_start=range_start,
        insert_before=insert_before,
        range_length=range_length,
    )
