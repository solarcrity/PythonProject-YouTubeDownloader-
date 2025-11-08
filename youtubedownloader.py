import argparse
import os
import sys
from pathlib import Path

#!/usr/bin/env python3
"""
YouTube downloader script using yt-dlp.

Usage examples:
    python youtubedownloader.py "https://www.youtube.com/watch?v=..." 
    python youtubedownloader.py -a -o "C:/Videos" "https://www.youtube.com/watch?v=..."
    python youtubedownloader.py --no-playlist <url or playlist-url>
"""


try:
        import yt_dlp as ytdl
except Exception:
        print("yt-dlp is required. Install with: pip install yt-dlp")
        sys.exit(1)


def progress_hook(d):
        status = d.get("status")
        if status == "downloading":
                pct = d.get("downloaded_bytes", 0) / max(d.get("total_bytes") or d.get("total_bytes_estimate") or 1, 1) * 100
                speed = d.get("speed")
                eta = d.get("eta")
                print(f"\rDownloading: {pct:5.1f}%  ETA: {eta or '-'}s  Speed: {human_readable(speed)}", end="", flush=True)
        elif status == "finished":
                print("\rDownload finished, post-processing..." + " " * 20)


def human_readable(num):
        if not num:
                return "-"
        for unit in ["B/s", "KB/s", "MB/s", "GB/s"]:
                if abs(num) < 1024.0:
                        return f"{num:3.1f}{unit}"
                num /= 1024.0
        return f"{num:.1f}TB/s"


def build_opts(output_dir: Path, audio_only: bool, no_playlist: bool, quiet: bool):
        outtmpl = str(output_dir / "%(title)s - %(id)s.%(ext)s")
        # format selection: for video try to merge best video+audio; for audio choose bestaudio
        if audio_only:
                fmt = "bestaudio/best"
                postprocessors = [{
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": "mp3",
                        "preferredquality": "192",
                }]
        else:
                # tries best video+audio and falls back to best
                fmt = "bestvideo+bestaudio/best"
                postprocessors = [{
                        "key": "FFmpegMerger"
                }]

        opts = {
                "format": fmt,
                "outtmpl": outtmpl,
                "noplaylist": no_playlist,
                "progress_hooks": [progress_hook],
                "quiet": quiet,
                "no_warnings": True,
                "ignoreerrors": True,
                "noprogress": False,
                "postprocessors": postprocessors,
                "retries": 3,
        }
        return opts


def download(urls, output_dir: Path, audio_only: bool, no_playlist: bool, quiet: bool):
        opts = build_opts(output_dir, audio_only, no_playlist, quiet)
        with ytdl.YoutubeDL(opts) as ydl:
                try:
                        ydl.download(urls)
                except ytdl.utils.DownloadError as e:
                        print(f"\nError: {e}")
                except Exception as e:
                        print(f"\nUnexpected error: {e}")


def parse_args():
        p = argparse.ArgumentParser(description="Simple YouTube downloader using yt-dlp")
        p.add_argument("urls", nargs="+", help="One or more YouTube URLs")
        p.add_argument("-o", "--output", default=".", help="Output directory (default: current dir)")
        p.add_argument("-a", "--audio", action="store_true", help="Download audio only (MP3)")
        p.add_argument("--no-playlist", action="store_true", help="Do not download playlists (download only the first video)")
        p.add_argument("-q", "--quiet", action="store_true", help="Suppress yt-dlp verbose output")
        return p.parse_args()


def main():
        args = parse_args()
        output_dir = Path(args.output).expanduser().resolve()
        output_dir.mkdir(parents=True, exist_ok=True)
        download(args.urls, output_dir, args.audio, args.no_playlist, args.quiet)
        print("\nDone.")


if __name__ == "__main__":
        main()