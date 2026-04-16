"""
Tool/function definitions in a model-agnostic schema.
Each tool maps to a function in `executor.py`.

Schema format is compatible with both Anthropic and OpenAI function-calling.
"""

TOOLS: list[dict] = [
    {
        "name": "get_user_playlists",
        "description": "Fetch all playlists owned or followed by the current Spotify user.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "name": "get_playlist_tracks",
        "description": "Get all tracks inside a specific playlist.",
        "parameters": {
            "type": "object",
            "properties": {
                "playlist_id": {
                    "type": "string",
                    "description": "The Spotify playlist ID.",
                }
            },
            "required": ["playlist_id"],
        },
    },
    {
        "name": "search_tracks",
        "description": "Search Spotify for tracks matching a query string.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query (e.g. artist name, song title, genre).",
                },
                "limit": {
                    "type": "integer",
                    "description": "Number of results to return (default 10, max 50).",
                },
            },
            "required": ["query"],
        },
    },
    {
        "name": "create_playlist",
        "description": "Create a new playlist for the current user.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Playlist name."},
                "description": {"type": "string", "description": "Optional playlist description."},
                "public": {"type": "boolean", "description": "Whether the playlist is public (default false)."},
            },
            "required": ["name"],
        },
    },
    {
        "name": "add_tracks_to_playlist",
        "description": "Add one or more tracks to an existing playlist.",
        "parameters": {
            "type": "object",
            "properties": {
                "playlist_id": {"type": "string", "description": "The Spotify playlist ID."},
                "track_uris": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of Spotify track URIs (e.g. 'spotify:track:...').",
                },
            },
            "required": ["playlist_id", "track_uris"],
        },
    },
    {
        "name": "remove_tracks_from_playlist",
        "description": "Remove one or more tracks from a playlist.",
        "parameters": {
            "type": "object",
            "properties": {
                "playlist_id": {"type": "string", "description": "The Spotify playlist ID."},
                "track_uris": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of Spotify track URIs to remove.",
                },
            },
            "required": ["playlist_id", "track_uris"],
        },
    },
    {
        "name": "rename_playlist",
        "description": "Rename a playlist and optionally update its description.",
        "parameters": {
            "type": "object",
            "properties": {
                "playlist_id": {"type": "string", "description": "The Spotify playlist ID."},
                "new_name": {"type": "string", "description": "New playlist name."},
                "new_description": {"type": "string", "description": "New playlist description (optional)."},
            },
            "required": ["playlist_id", "new_name"],
        },
    },
    {
        "name": "get_audio_features",
        "description": "Get audio features (BPM, energy, danceability, etc.) for a list of tracks.",
        "parameters": {
            "type": "object",
            "properties": {
                "track_ids": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of Spotify track IDs.",
                }
            },
            "required": ["track_ids"],
        },
    },
]
