"""
Executes tool calls dispatched by the AI agent.
Each function name here matches a tool name in `definitions.py`.
"""

from __future__ import annotations

import json
from typing import Any

import spotipy

from spotify.playlist_ops import (
    get_user_playlists,
    get_playlist_tracks,
    search_tracks,
    create_playlist,
    add_tracks_to_playlist,
    remove_tracks_from_playlist,
    rename_playlist,
)
from spotify.audio_features import get_audio_features


def execute_tool(
    sp: spotipy.Spotify,
    tool_name: str,
    tool_input: dict[str, Any],
) -> str:
    """
    Dispatch a tool call and return its result as a JSON string.

    Args:
        sp: Authenticated Spotify client.
        tool_name: Name of the tool to run.
        tool_input: Arguments for the tool.

    Returns:
        JSON-serialised result string.
    """
    result: Any

    match tool_name:
        case "get_user_playlists":
            result = get_user_playlists(sp)

        case "get_playlist_tracks":
            result = get_playlist_tracks(sp, playlist_id=tool_input["playlist_id"])

        case "search_tracks":
            result = search_tracks(
                sp,
                query=tool_input["query"],
                limit=tool_input.get("limit", 10),
            )

        case "create_playlist":
            result = create_playlist(
                sp,
                name=tool_input["name"],
                description=tool_input.get("description", ""),
                public=tool_input.get("public", False),
            )

        case "add_tracks_to_playlist":
            add_tracks_to_playlist(
                sp,
                playlist_id=tool_input["playlist_id"],
                track_uris=tool_input["track_uris"],
            )
            result = {"status": "ok", "added": len(tool_input["track_uris"])}

        case "remove_tracks_from_playlist":
            remove_tracks_from_playlist(
                sp,
                playlist_id=tool_input["playlist_id"],
                track_uris=tool_input["track_uris"],
            )
            result = {"status": "ok", "removed": len(tool_input["track_uris"])}

        case "rename_playlist":
            rename_playlist(
                sp,
                playlist_id=tool_input["playlist_id"],
                new_name=tool_input["new_name"],
                new_description=tool_input.get("new_description"),
            )
            result = {"status": "ok"}

        case "get_audio_features":
            result = get_audio_features(sp, track_ids=tool_input["track_ids"])

        case _:
            result = {"error": f"Unknown tool: {tool_name}"}

    return json.dumps(result)
