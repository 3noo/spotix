# SpotiX 🎵

A sleek command-line music downloader that fetches songs from Spotify playlists, albums, tracks, and artists.

![SpotiX](https://img.shields.io/badge/SpotiX-Music%20Downloader-00d4ff?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## ✨ Features

- **🎧 Spotify Playlist** - Download entire playlists
- **💿 Spotify Album** - Download full albums with cover art
- **🎵 Spotify Track** - Download single songs
- **👨‍🎤 Browse Artist** - Explore discography and pick albums
- **🔍 Manual Search** - Enter song names directly
- **🖼️ Album Art** - Automatically embeds cover art into MP3s
- **⏱️ ETA Timer** - Shows estimated time remaining
- **🎨 Beautiful UI** - Neon blue theme with animations

## 📸 Preview

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│   ███████╗██████╗  ██████╗ ████████╗██╗██╗  ██╗            │
│   ██╔════╝██╔══██╗██╔═══██╗╚══██╔══╝██║╚██╗██╔╝            │
│   ███████╗██████╔╝██║   ██║   ██║   ██║ ╚███╔╝             │
│   ╚════██║██╔═══╝ ██║   ██║   ██║   ██║ ██╔██╗             │
│   ███████║██║     ╚██████╔╝   ██║   ██║██╔╝ ██╗            │
│   ╚══════╝╚═╝      ╚═════╝    ╚═╝   ╚═╝╚═╝  ╚═╝            │
│                                                             │
│            ━━━ Music Downloader ━━━                         │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Installation

### Prerequisites
- Python 3.8+
- FFmpeg (for audio conversion)

### Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/spotix.git
cd spotix

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Make it executable (Linux/Mac)
chmod +x spotix
```

### Install FFmpeg

```bash
# Ubuntu/Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg

# Windows - Download from https://ffmpeg.org/download.html
```

## 📖 Usage

### Interactive Mode
```bash
./spotix
# or
python spotix.py
```

### Quick Commands
```bash
# Download a playlist
./spotix "https://open.spotify.com/playlist/xxxxx"

# Download songs by name
./spotix "Drake - God's Plan, Blinding Lights, Shape of You"
```

### Menu Options

| Option | Description |
|--------|-------------|
| `[1]` | **Spotify Playlist** - Paste playlist URL |
| `[2]` | **Spotify Album** - Paste album URL |
| `[3]` | **Spotify Track** - Paste single song URL |
| `[4]` | **Browse Artist** - Paste artist URL, pick albums |
| `[5]` | **Manual Search** - Type song names |
| `[q]` | Quit |

## 🔧 How It Works

```mermaid
flowchart LR
    A[Spotify URL] --> B[Scrape Embed Page]
    B --> C[Extract Track Data]
    C --> D[Search YouTube]
    D --> E[Download Audio]
    E --> F[Convert to MP3]
    F --> G[Embed Album Art]
    G --> H[Save to Folder]
```

1. **Scrapes Spotify** - Fetches track data from Spotify's embed pages (no API key needed!)
2. **Searches YouTube** - Finds matching audio on YouTube
3. **Downloads & Converts** - Uses yt-dlp + FFmpeg for high-quality MP3s
4. **Embeds Metadata** - Adds album art, title, artist to MP3 files

## 📁 Output Structure

```
downloads/
├── Playlist Name/
│   ├── Artist - Song 1.mp3
│   ├── Artist - Song 2.mp3
│   └── ...
├── Artist - Album Name/
│   ├── Artist - Track 1.mp3
│   └── ...
└── Singles/
    └── Artist - Song.mp3
```

## ⚙️ Dependencies

- `yt-dlp` - YouTube downloader
- `mutagen` - MP3 metadata/album art

## 🎯 Tips

- **Age-restricted content**: SpotiX auto-detects your browser cookies to bypass restrictions
- **Existing files**: Already downloaded songs are automatically skipped
- **Album art**: Cover art is embedded into every MP3 from Spotify sources

## 📄 License

MIT License - feel free to use and modify!

## 🤝 Contributing

PRs welcome! Feel free to improve the UI, add features, or fix bugs.

---

Made with 💙 and Python
