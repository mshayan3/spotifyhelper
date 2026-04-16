"""
Central configuration for spotifyhelper.
Values are loaded from environment variables or a .env file.
"""

import os
from dotenv import load_dotenv

load_dotenv()


# ── Spotify ──────────────────────────────────────────────────────────────────
SPOTIFY_CLIENT_ID: str = os.getenv("SPOTIFY_CLIENT_ID", "")
SPOTIFY_CLIENT_SECRET: str = os.getenv("SPOTIFY_CLIENT_SECRET", "")
SPOTIFY_REDIRECT_URI: str = os.getenv(
    "SPOTIFY_REDIRECT_URI", "http://localhost:8888/callback"
)

# OAuth scopes required by the agent
SPOTIFY_SCOPES: str = " ".join([
    "playlist-read-private",
    "playlist-read-collaborative",
    "playlist-modify-public",
    "playlist-modify-private",
    "user-library-read",
    "user-top-read",
])


# ── AI Model ──────────────────────────────────────────────────────────────────
# Supported providers: "anthropic", "openai"
AI_PROVIDER: str = os.getenv("AI_PROVIDER", "anthropic")
AI_MODEL: str = os.getenv("AI_MODEL", "claude-opus-4-6")

ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")


# ── Agent behaviour ───────────────────────────────────────────────────────────
MAX_AGENT_ITERATIONS: int = int(os.getenv("MAX_AGENT_ITERATIONS", "10"))
VERBOSE: bool = os.getenv("VERBOSE", "false").lower() == "true"
