# YouTube Downloader Script

A simple Python script to download YouTube videos or audio using [yt-dlp](https://github.com/yt-dlp/yt-dlp) and FFmpeg.

## Features
- Download single or multiple YouTube videos
- Download audio only (MP3)
- Custom output directory
- Playlist support (download all or just the first video)
- Progress display

## Requirements
- **Python 3.8+**
- **yt-dlp** Python package
- **FFmpeg** (must be on your PATH)

## Setup

### 1. Install Python
- [Download Python from python.org](https://www.python.org/downloads/windows)
- During install, check **"Add Python to PATH"**
- Verify in PowerShell:
  ```powershell
  python --version
  ```

### 2. Install yt-dlp
```powershell
python -m pip install --upgrade pip
python -m pip install -U yt-dlp
```

### 3. Install FFmpeg
- [Download FFmpeg for Windows](https://ffmpeg.org/download.html) (choose a static build)
- Extract and add the `bin` folder to your PATH
- Or use a package manager:
  ```powershell
  winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements
  # or
  choco install ffmpeg
  ```
- Verify:
  ```powershell
  ffmpeg -version
  ```

## Usage

Change to the script directory:
```powershell
cd "D:\HND\Programming\python pj"
```

### Download a single video
```powershell
python .\youtubedownloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Download audio only (MP3) to a folder
```powershell
python .\youtubedownloader.py -a -o "C:\Videos" "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Download multiple URLs
```powershell
python .\youtubedownloader.py "URL1" "URL2" "URL3"
```

### Download only the first video from a playlist
```powershell
python .\youtubedownloader.py --no-playlist "https://www.youtube.com/playlist?list=..."
```

### Suppress verbose output
```powershell
python .\youtubedownloader.py -q "URL"
```

## Troubleshooting
- **"Python was not found"**: Install Python and ensure it's on PATH. Disable Microsoft Store App execution aliases if needed.
- **yt-dlp not found**: Run the pip install command above.
- **FFmpeg errors**: Ensure `ffmpeg -version` works in PowerShell. Add FFmpeg's `bin` folder to PATH if needed.
- **Permission errors**: Use an output directory you own (e.g., Downloads) or run PowerShell as Administrator.

## License
MIT. See script for details.
