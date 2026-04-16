# spotifyhelper

An AI-powered agent that manages your Spotify playlists through natural language prompts.

## What it does

Give it a plain-English instruction and it figures out what Spotify API calls to make:

```
"Add 10 high-energy songs to my gym playlist"
"Remove all tracks under 100 BPM from Chill Vibes"
"Create a new playlist called 'Late Night Drive' with 20 mellow songs"
"Rename my workout playlist to 'Beast Mode' and update the description"
```

## Architecture

```
spotifyhelper/
├── main.py                    # CLI entry point
├── config/
│   └── settings.py            # All config loaded from .env
├── src/
│   ├── agent/
│   │   ├── base_agent.py      # Abstract agentic loop
│   │   ├── anthropic_agent.py # Claude implementation
│   │   ├── openai_agent.py    # GPT implementation
│   │   └── factory.py         # Picks agent based on AI_PROVIDER
│   ├── spotify/
│   │   ├── client.py          # OAuth + spotipy setup
│   │   ├── playlist_ops.py    # Read/write playlist operations
│   │   └── audio_features.py  # BPM, energy, danceability helpers
│   ├── tools/
│   │   ├── definitions.py     # Model-agnostic tool schemas
│   │   └── executor.py        # Dispatches tool calls → Spotify API
│   └── utils/
│       ├── logger.py
│       └── helpers.py
└── tests/
    ├── test_playlist_ops.py
    └── test_audio_features.py
```

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/spotifyhelper.git
cd spotifyhelper
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a Spotify app

1. Go to [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard)
2. Create a new app
3. Add `http://localhost:8888/callback` as a Redirect URI
4. Copy your **Client ID** and **Client Secret**

### 4. Configure environment variables

```bash
cp .env.example .env
# Edit .env and fill in your credentials
```

### 5. Run

**Single prompt:**
```bash
python main.py "Add 5 chill songs to my Late Night playlist"
```

**Interactive mode:**
```bash
python main.py --interactive
```

## Switching AI providers

In your `.env`:

```env
# Use Claude
AI_PROVIDER=anthropic
AI_MODEL=claude-opus-4-6
ANTHROPIC_API_KEY=sk-ant-...

# Or use GPT
AI_PROVIDER=openai
AI_MODEL=gpt-4o
OPENAI_API_KEY=sk-...
```

## Running tests

```bash
pytest tests/
```

## Available tools

| Tool | Description |
|------|-------------|
| `get_user_playlists` | List all your playlists |
| `get_playlist_tracks` | Get tracks in a playlist |
| `search_tracks` | Search for songs |
| `create_playlist` | Create a new playlist |
| `add_tracks_to_playlist` | Add songs to a playlist |
| `remove_tracks_from_playlist` | Remove songs from a playlist |
| `rename_playlist` | Rename / update description |
| `get_audio_features` | Get BPM, energy, danceability, etc. |
