"""
Miscellaneous utility functions.
"""

from __future__ import annotations


def ms_to_minutes(ms: int) -> str:
    """Convert milliseconds to a 'm:ss' string."""
    seconds = ms // 1000
    return f"{seconds // 60}:{seconds % 60:02d}"


def chunk_list(lst: list, size: int) -> list[list]:
    """Split a list into chunks of `size`."""
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def format_track(track: dict) -> str:
    """Return a human-readable one-line string for a track dict."""
    artists = ", ".join(track.get("artists", []))
    name = track.get("name", "Unknown")
    return f"{name} — {artists}"
