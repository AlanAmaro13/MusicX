import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from spotdl import Spotdl


def main():
    parser = argparse.ArgumentParser(
        prog="musicx",
        description="Download songs from a Spotify playlist",
    )
    parser.add_argument(
        "url",
        help="Spotify playlist URL (e.g. https://open.spotify.com/playlist/...)",
    )
    parser.add_argument(
        "--output", "-o",
        default="./downloads",
        help="Output directory (default: ./downloads)",
    )
    parser.add_argument(
        "--format", "-f",
        default="mp3",
        choices=["mp3", "flac", "opus", "m4a", "ogg"],
        help="Audio format (default: mp3)",
    )

    args = parser.parse_args()

    load_dotenv()

    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")

    if not client_id or not client_secret:
        print("Error: SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET must be set in .env")
        print("Copy .env.example to .env and fill in your credentials.")
        sys.exit(1)
    playlist_url = args.url.strip()
    output_dir = str(Path(args.output).resolve())

    if not playlist_url.startswith(("https://open.spotify.com/playlist/", "spotify:playlist:")):
        print("Error: URL must be a Spotify playlist URL")
        print("Example: https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M")
        sys.exit(1)

    Path(output_dir).mkdir(parents=True, exist_ok=True)

    spotdl_client = Spotdl(
        client_id=client_id,
        client_secret=client_secret,
        downloader_settings={
            "output": output_dir,
            "format": args.format,
        },
    )

    print(f"Playlist: {playlist_url}")
    print(f"Output:   {output_dir}")
    print(f"Format:   {args.format}")
    print("-" * 50)

    print("Fetching playlist tracks...")
    songs = spotdl_client.search([playlist_url])

    if not songs:
        print("No tracks found in playlist.")
        sys.exit(0)

    print(f"Found {len(songs)} tracks. Downloading...\n")
    results = spotdl_client.download_songs(songs)

    success = sum(1 for r in results if r is not None)
    failed = len(results) - success

    print("-" * 50)
    print(f"Done! {success} downloaded, {failed} failed.")
    if success > 0:
        print(f"Saved to: {output_dir}")


if __name__ == "__main__":
    main()
