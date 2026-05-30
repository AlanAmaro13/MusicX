# MusicX

Download songs from any Spotify playlist — fast, simple, DRM-free.

MusicX takes a Spotify playlist URL and downloads every track as high-quality audio files via YouTube matching. Built on [spotDL](https://github.com/spotDL/spotify-downloader).

## Prerequisites

| Requirement | Install |
|---|---|
| Python 3.10+ | [python.org](https://www.python.org/downloads/) |
| ffmpeg | `sudo apt install ffmpeg` (Linux) / `brew install ffmpeg` (macOS) / `winget install ffmpeg` (Windows) |
| Spotify API credentials | Free — see [Setup](#setup) below |

## Setup

### 1. Clone and install

```bash
git clone <repo-url> && cd MusicX
pip install -r requirements.txt
```

### 2. Get Spotify API credentials

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Click **Create App** — give it any name (e.g. "MusicX")
3. Copy your **Client ID** and **Client Secret**

### 3. Configure credentials

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```
SPOTIFY_CLIENT_ID=abc123...
SPOTIFY_CLIENT_SECRET=xyz789...
```

## Usage

```bash
python main.py <playlist-url> [options]
```

### Arguments

| Argument | Required | Description |
|---|---|---|
| `url` | Yes | Spotify playlist URL or URI |
| `--output`, `-o` | No | Output directory (default: `./downloads`) |
| `--format`, `-f` | No | Audio format: `mp3` (default), `flac`, `opus`, `m4a`, `ogg` |

### Examples

```bash
# Download a playlist to the default directory as MP3
python main.py "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M"

# Custom output directory
python main.py "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M" -o ~/Music

# Download in FLAC quality
python main.py "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M" -f flac -o ~/Music

# Use a Spotify URI instead of URL
python main.py "spotify:playlist:37i9dQZF1DXcBWIGoYBM5M"
```

## Supported URL Formats

- `https://open.spotify.com/playlist/<id>`
- `https://open.spotify.com/playlist/<id>?si=...`
- `spotify:playlist:<id>`

## How It Works

1. **Fetch** — Retrieves track metadata (title, artist, album) from Spotify via the Web API
2. **Match** — Searches YouTube for the best audio match for each track
3. **Download** — Downloads the audio stream and converts it to your chosen format using ffmpeg
4. **Tag** — Embeds ID3 tags (title, artist, album, artwork) into each file

## File Naming

Files are saved as: `{artist} - {title}.mp3`

## Troubleshooting

| Problem | Fix |
|---|---|
| `SPOTIFY_CLIENT_ID must be set` | Create `.env` from `.env.example` and add your credentials |
| `ffmpeg is not installed` | Install ffmpeg (see [Prerequisites](#prerequisites)) |
| `No tracks found in playlist` | Verify the playlist URL is correct and the playlist is public |
| Downloads are slow | Normal — each track requires a YouTube search. 50 tracks takes ~5-10 min |

## License

MIT
