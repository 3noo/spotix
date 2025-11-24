#!/usr/bin/env python3
"""
SpotiX - Music Downloader
-------------------------
Download music from Spotify playlists OR by song names.
"""

import sys
import os
import re
import json
import time
import shutil
import urllib.request
import yt_dlp
from mutagen.mp3 import MP3
from mutagen.id3 import ID3, APIC, TIT2, TPE1, TALB

# ═══════════════════════════════════════════════════════════════════════════════
# COLORS & STYLING - Neon Blue & Black Theme
# ═══════════════════════════════════════════════════════════════════════════════

class C:
    # Neon Blue shades
    NEON = '\033[38;5;39m'       # Bright neon blue
    CYAN = '\033[38;5;51m'       # Cyan
    BLUE = '\033[38;5;33m'       # Deep blue
    ICE = '\033[38;5;123m'       # Ice blue
    ELECTRIC = '\033[38;5;45m'   # Electric blue
    
    # Status colors
    SUCCESS = '\033[38;5;46m'    # Neon green
    WARN = '\033[38;5;226m'      # Yellow
    ERROR = '\033[38;5;196m'     # Red
    
    # Neutrals
    WHITE = '\033[38;5;255m'
    GRAY = '\033[38;5;245m'
    DARK = '\033[38;5;236m'
    
    # Styles
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RESET = '\033[0m'
    
    # Background
    BG_DARK = '\033[48;5;233m'


def clear_line():
    print('\033[2K\033[1G', end='', flush=True)

def move_up(n=1):
    print(f'\033[{n}A', end='', flush=True)

def hide_cursor():
    print('\033[?25l', end='', flush=True)

def show_cursor():
    print('\033[?25h', end='', flush=True)


# ═══════════════════════════════════════════════════════════════════════════════
# UI COMPONENTS
# ═══════════════════════════════════════════════════════════════════════════════

def print_banner():
    """Print the SpotiX banner with neon blue theme."""
    banner = f"""
{C.DARK}┌─────────────────────────────────────────────────────────────┐{C.RESET}
{C.DARK}│{C.RESET}                                                             {C.DARK}│{C.RESET}
{C.DARK}│{C.RESET}   {C.NEON}{C.BOLD}███████╗██████╗  ██████╗ ████████╗██╗{C.ELECTRIC}██╗  ██╗{C.RESET}        {C.DARK}│{C.RESET}
{C.DARK}│{C.RESET}   {C.NEON}{C.BOLD}██╔════╝██╔══██╗██╔═══██╗╚══██╔══╝██║{C.ELECTRIC}╚██╗██╔╝{C.RESET}        {C.DARK}│{C.RESET}
{C.DARK}│{C.RESET}   {C.CYAN}{C.BOLD}███████╗██████╔╝██║   ██║   ██║   ██║{C.ELECTRIC} ╚███╔╝{C.RESET}         {C.DARK}│{C.RESET}
{C.DARK}│{C.RESET}   {C.CYAN}{C.BOLD}╚════██║██╔═══╝ ██║   ██║   ██║   ██║{C.ELECTRIC} ██╔██╗{C.RESET}         {C.DARK}│{C.RESET}
{C.DARK}│{C.RESET}   {C.BLUE}{C.BOLD}███████║██║     ╚██████╔╝   ██║   ██║{C.ELECTRIC}██╔╝ ██╗{C.RESET}        {C.DARK}│{C.RESET}
{C.DARK}│{C.RESET}   {C.BLUE}{C.BOLD}╚══════╝╚═╝      ╚═════╝    ╚═╝   ╚═╝{C.ELECTRIC}╚═╝  ╚═╝{C.RESET}        {C.DARK}│{C.RESET}
{C.DARK}│{C.RESET}                                                             {C.DARK}│{C.RESET}
{C.DARK}│{C.RESET}            {C.GRAY}━━━ {C.ICE}Music Downloader{C.GRAY} ━━━{C.RESET}                      {C.DARK}│{C.RESET}
{C.DARK}│{C.RESET}                                                             {C.DARK}│{C.RESET}
{C.DARK}└─────────────────────────────────────────────────────────────┘{C.RESET}
"""
    for line in banner.split('\n'):
        print(line)
        time.sleep(0.015)


def print_menu():
    """Print the mode selection menu."""
    print(f"""
  {C.NEON}┌──────────────────────────────────────────┐{C.RESET}
  {C.NEON}│{C.RESET}  {C.WHITE}Select download mode:{C.RESET}                   {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}   {C.ELECTRIC}[1]{C.RESET} {C.WHITE}Spotify Playlist{C.RESET}                  {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}       {C.GRAY}Download entire playlist{C.RESET}           {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}   {C.ELECTRIC}[2]{C.RESET} {C.WHITE}Spotify Album{C.RESET}                     {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}       {C.GRAY}Download full album{C.RESET}                {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}   {C.ELECTRIC}[3]{C.RESET} {C.WHITE}Spotify Track{C.RESET}                     {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}       {C.GRAY}Download single song{C.RESET}               {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}   {C.ELECTRIC}[4]{C.RESET} {C.WHITE}Browse Artist{C.RESET}                     {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}       {C.GRAY}Pick albums from artist{C.RESET}            {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}   {C.ELECTRIC}[5]{C.RESET} {C.WHITE}Manual Search{C.RESET}                     {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}       {C.GRAY}Enter song names manually{C.RESET}          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}   {C.DARK}[q]{C.RESET} {C.GRAY}Quit{C.RESET}                              {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                          {C.NEON}│{C.RESET}
  {C.NEON}└──────────────────────────────────────────┘{C.RESET}
""")


def spinner(text, duration=1):
    """Show a spinner animation."""
    frames = ['⣾', '⣽', '⣻', '⢿', '⡿', '⣟', '⣯', '⣷']
    end_time = time.time() + duration
    i = 0
    hide_cursor()
    while time.time() < end_time:
        print(f'\r  {C.NEON}{frames[i % len(frames)]}{C.RESET} {C.GRAY}{text}{C.RESET}', end='', flush=True)
        time.sleep(0.08)
        i += 1
    clear_line()
    show_cursor()


def loading_bar(text, steps=20, duration=1):
    """Show a loading bar animation."""
    hide_cursor()
    for i in range(steps + 1):
        progress = i / steps
        filled = int(progress * 30)
        # Gradient effect
        bar = ""
        for j in range(30):
            if j < filled:
                if j < 10:
                    bar += f"{C.BLUE}█"
                elif j < 20:
                    bar += f"{C.CYAN}█"
                else:
                    bar += f"{C.NEON}█"
            else:
                bar += f"{C.DARK}░"
        bar += C.RESET
        
        percent = int(progress * 100)
        print(f'\r  {bar} {C.WHITE}{percent:3d}%{C.RESET} {C.GRAY}{text}{C.RESET}', end='', flush=True)
        time.sleep(duration / steps)
    print()
    show_cursor()


def progress_bar(current, total, width=40):
    """Generate a progress bar string with gradient."""
    progress = current / total if total > 0 else 0
    filled = int(progress * width)
    
    bar = ""
    for i in range(width):
        if i < filled:
            if i < width // 3:
                bar += f"{C.BLUE}━"
            elif i < 2 * width // 3:
                bar += f"{C.CYAN}━"
            else:
                bar += f"{C.NEON}━"
        else:
            bar += f"{C.DARK}─"
    bar += C.RESET
    
    percent = int(progress * 100)
    return f"{bar} {C.WHITE}{percent:3d}%{C.RESET}"


def print_section(title):
    """Print a section header."""
    print()
    print(f"  {C.NEON}▸{C.RESET} {C.BOLD}{C.WHITE}{title}{C.RESET}")
    print(f"  {C.DARK}{'─' * 50}{C.RESET}")


def print_info(label, value):
    """Print an info line."""
    print(f"    {C.GRAY}{label}:{C.RESET} {C.WHITE}{value}{C.RESET}")


def print_success(message):
    print(f"\n  {C.SUCCESS}✓{C.RESET} {C.WHITE}{message}{C.RESET}")


def print_error(message):
    print(f"\n  {C.ERROR}✗{C.RESET} {C.WHITE}{message}{C.RESET}")


def print_completion_banner(success=True, stats=None):
    """Print completion banner."""
    if success:
        print(f"""
{C.NEON}┌─────────────────────────────────────────────────────────────┐{C.RESET}
{C.NEON}│{C.RESET}                                                             {C.NEON}│{C.RESET}
{C.NEON}│{C.RESET}       {C.SUCCESS}★{C.RESET}  {C.WHITE}{C.BOLD}Download Complete!{C.RESET}  {C.SUCCESS}★{C.RESET}                        {C.NEON}│{C.RESET}
{C.NEON}│{C.RESET}                                                             {C.NEON}│{C.RESET}
{C.NEON}│{C.RESET}       {C.ICE}Enjoy your music!{C.RESET}                                 {C.NEON}│{C.RESET}
{C.NEON}│{C.RESET}                                                             {C.NEON}│{C.RESET}
{C.NEON}└─────────────────────────────────────────────────────────────┘{C.RESET}
""")
    else:
        print(f"""
{C.WARN}┌─────────────────────────────────────────────────────────────┐{C.RESET}
{C.WARN}│{C.RESET}                                                             {C.WARN}│{C.RESET}
{C.WARN}│{C.RESET}       {C.WARN}⚠{C.RESET}  {C.WHITE}Download finished with some errors{C.RESET}            {C.WARN}│{C.RESET}
{C.WARN}│{C.RESET}                                                             {C.WARN}│{C.RESET}
{C.WARN}└─────────────────────────────────────────────────────────────┘{C.RESET}
""")


# ═══════════════════════════════════════════════════════════════════════════════
# CORE FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def get_playlist_id(url):
    """Extract playlist ID from Spotify URL."""
    if "spotify:playlist:" in url:
        return url.split("spotify:playlist:")[1]
    match = re.search(r'playlist/([a-zA-Z0-9]+)', url)
    return match.group(1) if match else None


def get_album_id(url):
    """Extract album ID from Spotify URL."""
    if "spotify:album:" in url:
        return url.split("spotify:album:")[1]
    match = re.search(r'album/([a-zA-Z0-9]+)', url)
    return match.group(1) if match else None


def get_track_id(url):
    """Extract track ID from Spotify URL."""
    if "spotify:track:" in url:
        return url.split("spotify:track:")[1]
    match = re.search(r'track/([a-zA-Z0-9]+)', url)
    return match.group(1) if match else None


def get_artist_id(url):
    """Extract artist ID from Spotify URL."""
    if "spotify:artist:" in url:
        return url.split("spotify:artist:")[1]
    match = re.search(r'artist/([a-zA-Z0-9]+)', url)
    return match.group(1) if match else None


def fetch_playlist_data(playlist_id):
    """Fetch playlist data from Spotify's embed page."""
    embed_url = f"https://open.spotify.com/embed/playlist/{playlist_id}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml',
        'Accept-Language': 'en-US,en;q=0.9',
    }
    
    try:
        req = urllib.request.Request(embed_url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            page_html = response.read().decode('utf-8')
        
        match = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.+?)</script>', page_html, re.DOTALL)
        if not match:
            return None, []
        
        data = json.loads(match.group(1))
        entity = data['props']['pageProps']['state']['data']['entity']
        
        playlist_name = entity.get('name', 'Unknown Playlist')
        track_list = entity.get('trackList', [])
        
        tracks = []
        for track in track_list:
            title = track.get('title', '')
            subtitle = track.get('subtitle', '')
            if title and subtitle:
                artist = subtitle.split(',')[0].strip()
                tracks.append(f"{artist} - {title}")
        
        return playlist_name, tracks
        
    except Exception:
        return None, []


def fetch_album_data(album_id):
    """Fetch album data from Spotify's embed page."""
    embed_url = f"https://open.spotify.com/embed/album/{album_id}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml',
        'Accept-Language': 'en-US,en;q=0.9',
    }
    
    try:
        req = urllib.request.Request(embed_url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            page_html = response.read().decode('utf-8')
        
        match = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.+?)</script>', page_html, re.DOTALL)
        if not match:
            return None, None, []
        
        data = json.loads(match.group(1))
        entity = data['props']['pageProps']['state']['data']['entity']
        
        album_name = entity.get('name', 'Unknown Album')
        
        # Get artist name from the album
        artists = entity.get('artists', [])
        artist_name = artists[0].get('name', 'Unknown Artist') if artists else 'Unknown Artist'
        
        track_list = entity.get('trackList', [])
        
        tracks = []
        for track in track_list:
            title = track.get('title', '')
            subtitle = track.get('subtitle', '')
            if title:
                # Use subtitle artist if available, otherwise use album artist
                if subtitle:
                    track_artist = subtitle.split(',')[0].strip()
                else:
                    track_artist = artist_name
                tracks.append(f"{track_artist} - {title}")
        
        return album_name, artist_name, tracks
        
    except Exception:
        return None, None, []


def fetch_track_data(track_id):
    """Fetch single track data from Spotify's embed page."""
    embed_url = f"https://open.spotify.com/embed/track/{track_id}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml',
        'Accept-Language': 'en-US,en;q=0.9',
    }
    
    try:
        req = urllib.request.Request(embed_url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            page_html = response.read().decode('utf-8')
        
        match = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.+?)</script>', page_html, re.DOTALL)
        if not match:
            return None
        
        data = json.loads(match.group(1))
        entity = data['props']['pageProps']['state']['data']['entity']
        
        title = entity.get('name', 'Unknown Track')
        artists = entity.get('artists', [])
        artist_name = artists[0].get('name', 'Unknown Artist') if artists else 'Unknown Artist'
        
        # Get album info for cover art
        album_info = entity.get('albumOfTrack', {})
        album_name = album_info.get('name', '')
        
        # Get cover art URL
        cover_art = album_info.get('coverArt', {})
        sources = cover_art.get('sources', [])
        cover_url = sources[0].get('url', '') if sources else ''
        
        return {
            'title': title,
            'artist': artist_name,
            'album': album_name,
            'cover_url': cover_url,
            'query': f"{artist_name} - {title}"
        }
        
    except Exception:
        return None


def fetch_artist_data(artist_id):
    """Fetch artist discography from Spotify."""
    # We'll use the artist page to get albums
    url = f"https://open.spotify.com/artist/{artist_id}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml',
        'Accept-Language': 'en-US,en;q=0.9',
    }
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            page_html = response.read().decode('utf-8')
        
        # Extract artist name from title
        title_match = re.search(r'<title>(.+?)</title>', page_html)
        artist_name = title_match.group(1).replace(' | Spotify', '').strip() if title_match else 'Unknown Artist'
        
        # Find all album links
        album_pattern = r'href="/album/([a-zA-Z0-9]+)"[^>]*>([^<]+)</a>'
        albums_found = re.findall(album_pattern, page_html)
        
        # Deduplicate and clean
        seen = set()
        albums = []
        for album_id, album_name in albums_found:
            if album_id not in seen and album_name.strip():
                seen.add(album_id)
                albums.append({
                    'id': album_id,
                    'name': album_name.strip()
                })
        
        # If regex didn't find albums, try embed page
        if not albums:
            embed_url = f"https://open.spotify.com/embed/artist/{artist_id}"
            req = urllib.request.Request(embed_url, headers=headers)
            with urllib.request.urlopen(req, timeout=30) as response:
                page_html = response.read().decode('utf-8')
            
            match = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.+?)</script>', page_html, re.DOTALL)
            if match:
                data = json.loads(match.group(1))
                entity = data.get('props', {}).get('pageProps', {}).get('state', {}).get('data', {}).get('entity', {})
                artist_name = entity.get('name', artist_name)
                
                # Get albums from visuals or profile
                discography = entity.get('discography', {})
                for release in discography.get('albums', {}).get('items', []):
                    album_id = release.get('id', '')
                    album_name = release.get('name', '')
                    if album_id and album_name:
                        albums.append({'id': album_id, 'name': album_name})
        
        return artist_name, albums[:20]  # Limit to 20 albums
        
    except Exception as e:
        return None, []


def download_cover_art(cover_url):
    """Download album cover art and return bytes."""
    if not cover_url:
        return None
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        req = urllib.request.Request(cover_url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as response:
            return response.read()
    except Exception:
        return None


def embed_album_art(mp3_path, cover_data, title=None, artist=None, album=None):
    """Embed album art and metadata into MP3 file."""
    if not os.path.exists(mp3_path):
        return False
    
    try:
        # Load or create ID3 tags
        try:
            audio = MP3(mp3_path, ID3=ID3)
            if audio.tags is None:
                audio.add_tags()
        except Exception:
            audio = MP3(mp3_path)
            audio.add_tags()
        
        # Add cover art
        if cover_data:
            audio.tags.add(
                APIC(
                    encoding=3,  # UTF-8
                    mime='image/jpeg',
                    type=3,  # Cover (front)
                    desc='Cover',
                    data=cover_data
                )
            )
        
        # Add metadata
        if title:
            audio.tags.add(TIT2(encoding=3, text=title))
        if artist:
            audio.tags.add(TPE1(encoding=3, text=artist))
        if album:
            audio.tags.add(TALB(encoding=3, text=album))
        
        audio.save()
        return True
    except Exception:
        return False


def clean_filename(name):
    """Remove invalid characters from filename."""
    return re.sub(r'[\\/*?:"<>|]', "", name).strip()


def detect_browser():
    """Detect which browser to use for cookies."""
    # Try common browsers in order of preference
    browsers = ['firefox', 'chrome', 'chromium', 'brave', 'edge', 'opera', 'vivaldi']
    
    for browser in browsers:
        try:
            # Test if we can extract cookies from this browser
            ydl_opts = {
                'quiet': True,
                'cookiesfrombrowser': (browser,),
                'extract_flat': True,
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Just try to initialize - if browser not available, it will fail
                pass
            return browser
        except Exception:
            continue
    return None


def download_track(query, output_folder):
    """Download a single track using yt-dlp."""
    clean_name = clean_filename(query)
    output_file = os.path.join(output_folder, f'{clean_name}.%(ext)s')
    mp3_path = os.path.join(output_folder, f'{clean_name}.mp3')
    
    if os.path.exists(mp3_path):
        return "skipped"
    
    # Base options
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_file,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': True,
        'no_warnings': True,
        'ignoreerrors': True,
        'noplaylist': True,
        'age_limit': None,  # No age limit
    }
    
    # Try with cookies from browser to bypass age restriction
    browser = detect_browser()
    if browser:
        ydl_opts['cookiesfrombrowser'] = (browser,)
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([f"ytsearch1:{query}"])
        
        if os.path.exists(mp3_path):
            return "success"
        
        # If first attempt failed, try without cookies (might work for some videos)
        if browser:
            del ydl_opts['cookiesfrombrowser']
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([f"ytsearch1:{query}"])
            
            if os.path.exists(mp3_path):
                return "success"
        
        return "failed"
    except Exception:
        return "failed"


def download_track(query, output_folder, cover_data=None, metadata=None):
    """Download a single track using yt-dlp, optionally with album art."""
    clean_name = clean_filename(query)
    output_file = os.path.join(output_folder, f'{clean_name}.%(ext)s')
    mp3_path = os.path.join(output_folder, f'{clean_name}.mp3')
    
    if os.path.exists(mp3_path):
        return "skipped"
    
    # Base options
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_file,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': True,
        'no_warnings': True,
        'ignoreerrors': True,
        'noplaylist': True,
        'age_limit': None,  # No age limit
    }
    
    # Try with cookies from browser to bypass age restriction
    browser = detect_browser()
    if browser:
        ydl_opts['cookiesfrombrowser'] = (browser,)
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([f"ytsearch1:{query}"])
        
        if os.path.exists(mp3_path):
            # Embed album art and metadata if available
            if cover_data or metadata:
                title = metadata.get('title') if metadata else None
                artist = metadata.get('artist') if metadata else None
                album = metadata.get('album') if metadata else None
                embed_album_art(mp3_path, cover_data, title, artist, album)
            return "success"
        
        # If first attempt failed, try without cookies
        if browser:
            del ydl_opts['cookiesfrombrowser']
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([f"ytsearch1:{query}"])
            
            if os.path.exists(mp3_path):
                if cover_data or metadata:
                    title = metadata.get('title') if metadata else None
                    artist = metadata.get('artist') if metadata else None
                    album = metadata.get('album') if metadata else None
                    embed_album_art(mp3_path, cover_data, title, artist, album)
                return "success"
        
        return "failed"
    except Exception:
        return "failed"


def format_time(seconds):
    """Format seconds into human readable time."""
    if seconds < 60:
        return f"{int(seconds)}s"
    elif seconds < 3600:
        mins = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{mins}m {secs}s"
    else:
        hours = int(seconds // 3600)
        mins = int((seconds % 3600) // 60)
        return f"{hours}h {mins}m"


def download_tracks(tracks, folder_name, cover_url=None, album_name=None):
    """Download a list of tracks with progress display and ETA."""
    os.makedirs(folder_name, exist_ok=True)
    
    # Download cover art once if provided
    cover_data = None
    if cover_url:
        cover_data = download_cover_art(cover_url)
    
    successful = 0
    skipped = 0
    failed = 0
    start_time = time.time()
    track_times = []  # Track download times for ETA
    
    for i, track in enumerate(tracks, 1):
        track_start = time.time()
        
        # Calculate ETA
        eta_str = ""
        if track_times:
            avg_time = sum(track_times) / len(track_times)
            remaining = (len(tracks) - i + 1) * avg_time
            eta_str = f" {C.DARK}│{C.RESET} {C.GRAY}ETA: {format_time(remaining)}{C.RESET}"
        
        # Show current track with ETA
        display_name = track[:40] + '...' if len(track) > 40 else track
        clear_line()
        print(f"\r  {C.GRAY}[{i:02d}/{len(tracks):02d}]{C.RESET} {C.CYAN}⟳{C.RESET} {display_name}{eta_str}", end='', flush=True)
        
        # Parse track metadata
        metadata = None
        if ' - ' in track:
            parts = track.split(' - ', 1)
            metadata = {
                'artist': parts[0].strip(),
                'title': parts[1].strip(),
                'album': album_name or ''
            }
        
        # Download
        result = download_track(track, folder_name, cover_data, metadata)
        
        # Track time for ETA calculation
        track_time = time.time() - track_start
        if result != "skipped":
            track_times.append(track_time)
        
        # Show result
        clear_line()
        if result == "success":
            print(f"\r  {C.GRAY}[{i:02d}/{len(tracks):02d}]{C.RESET} {C.SUCCESS}✓{C.RESET} {display_name} {C.DARK}({track_time:.1f}s){C.RESET}")
            successful += 1
        elif result == "skipped":
            print(f"\r  {C.GRAY}[{i:02d}/{len(tracks):02d}]{C.RESET} {C.WARN}⊘{C.RESET} {C.GRAY}{display_name} (exists){C.RESET}")
            skipped += 1
        else:
            print(f"\r  {C.GRAY}[{i:02d}/{len(tracks):02d}]{C.RESET} {C.ERROR}✗{C.RESET} {display_name}")
            failed += 1
        
        # Progress bar with percentage
        percent = int((i / len(tracks)) * 100)
        print(f"  {progress_bar(i, len(tracks))}")
        move_up(1)
    
    elapsed = time.time() - start_time
    
    return successful, skipped, failed, elapsed


# ═══════════════════════════════════════════════════════════════════════════════
# MODE HANDLERS
# ═══════════════════════════════════════════════════════════════════════════════

def mode_spotify():
    """Handle Spotify playlist mode."""
    print(f"\n  {C.GRAY}Enter Spotify playlist URL:{C.RESET}")
    print(f"  {C.DARK}(e.g., https://open.spotify.com/playlist/xxxxx){C.RESET}\n")
    
    url = input(f"  {C.NEON}▸{C.RESET} ").strip()
    
    if not url:
        print_error("No URL provided")
        return
    
    playlist_id = get_playlist_id(url)
    if not playlist_id:
        print_error("Invalid Spotify URL")
        return
    
    print()
    spinner("Connecting to Spotify...", 0.5)
    loading_bar("Fetching playlist data", steps=15, duration=0.8)
    
    playlist_name, tracks = fetch_playlist_data(playlist_id)
    
    if not tracks:
        print_error("No tracks found. Make sure the playlist is public.")
        return
    
    # Show info
    print_section("Playlist Info")
    print_info("Name", f"{C.NEON}{playlist_name}{C.RESET}")
    print_info("Tracks", f"{len(tracks)} songs")
    
    folder_name = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads", clean_filename(playlist_name))
    print_info("Output", folder_name)
    
    # Preview
    print_section("Track List")
    for i, track in enumerate(tracks[:5], 1):
        print(f"    {C.GRAY}{i}.{C.RESET} {track}")
    if len(tracks) > 5:
        print(f"    {C.GRAY}... and {len(tracks) - 5} more{C.RESET}")
    
    # Confirm
    print()
    confirm = input(f"  {C.GRAY}Start download? [{C.RESET}Y{C.GRAY}/{C.RESET}n{C.GRAY}]:{C.RESET} ").strip().lower()
    if confirm == 'n':
        print(f"\n  {C.GRAY}Cancelled.{C.RESET}\n")
        return
    
    # Download
    print_section("Downloading")
    print()
    
    successful, skipped, failed, elapsed = download_tracks(tracks, folder_name)
    
    # Summary
    print()
    print()
    print_section("Summary")
    print(f"""
    {C.SUCCESS}✓ Downloaded:{C.RESET}  {successful}
    {C.WARN}⊘ Skipped:{C.RESET}     {skipped}
    {C.ERROR}✗ Failed:{C.RESET}      {failed}
    
    {C.GRAY}Time:{C.RESET}          {elapsed:.1f}s
    {C.GRAY}Location:{C.RESET}      {folder_name}
    """)
    
    print_completion_banner(success=(failed == 0))


def mode_manual():
    """Handle manual song search mode."""
    print(f"""
  {C.NEON}┌──────────────────────────────────────────┐{C.RESET}
  {C.NEON}│{C.RESET}  {C.WHITE}Enter song names separated by comma{C.RESET}    {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}Example:{C.RESET}                                {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.ICE}Drake - God's Plan, Blinding Lights{C.RESET}     {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                          {C.NEON}│{C.RESET}
  {C.NEON}└──────────────────────────────────────────┘{C.RESET}
""")
    
    songs_input = input(f"  {C.NEON}▸{C.RESET} ").strip()
    
    if not songs_input:
        print_error("No songs provided")
        return
    
    # Parse songs
    tracks = [s.strip() for s in songs_input.split(',') if s.strip()]
    
    if not tracks:
        print_error("No valid songs found")
        return
    
    # Get folder name
    print(f"\n  {C.GRAY}Enter folder name (or press Enter for 'My Music'):{C.RESET}")
    folder_input = input(f"  {C.NEON}▸{C.RESET} ").strip()
    folder_name_base = folder_input if folder_input else "My Music"
    
    folder_name = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads", clean_filename(folder_name_base))
    
    # Show info
    print_section("Download Info")
    print_info("Songs", f"{len(tracks)} tracks")
    print_info("Folder", folder_name_base)
    print_info("Output", folder_name)
    
    # Preview
    print_section("Track List")
    for i, track in enumerate(tracks[:10], 1):
        print(f"    {C.GRAY}{i}.{C.RESET} {track}")
    if len(tracks) > 10:
        print(f"    {C.GRAY}... and {len(tracks) - 10} more{C.RESET}")
    
    # Confirm
    print()
    confirm = input(f"  {C.GRAY}Start download? [{C.RESET}Y{C.GRAY}/{C.RESET}n{C.GRAY}]:{C.RESET} ").strip().lower()
    if confirm == 'n':
        print(f"\n  {C.GRAY}Cancelled.{C.RESET}\n")
        return
    
    # Download
    print_section("Downloading")
    print()
    
    successful, skipped, failed, elapsed = download_tracks(tracks, folder_name)
    
    # Summary
    print()
    print()
    print_section("Summary")
    print(f"""
    {C.SUCCESS}✓ Downloaded:{C.RESET}  {successful}
    {C.WARN}⊘ Skipped:{C.RESET}     {skipped}
    {C.ERROR}✗ Failed:{C.RESET}      {failed}
    
    {C.GRAY}Time:{C.RESET}          {elapsed:.1f}s
    {C.GRAY}Location:{C.RESET}      {folder_name}
    """)
    
    print_completion_banner(success=(failed == 0))


def mode_album():
    """Handle album download mode using Spotify album links."""
    print(f"""
  {C.NEON}┌──────────────────────────────────────────────────────────┐{C.RESET}
  {C.NEON}│{C.RESET}  {C.WHITE}Paste a Spotify album link{C.RESET}                            {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}Example:{C.RESET}                                              {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.ICE}https://open.spotify.com/album/4yP0hdKOZP...{C.RESET}          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}How to get it:{C.RESET}                                       {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}Spotify → Album → Share → Copy link{C.RESET}                  {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                                          {C.NEON}│{C.RESET}
  {C.NEON}└──────────────────────────────────────────────────────────┘{C.RESET}
""")
    
    url = input(f"  {C.NEON}▸{C.RESET} ").strip()
    
    if not url:
        print_error("No URL provided")
        return
    
    album_id = get_album_id(url)
    if not album_id:
        print_error("Invalid Spotify album URL")
        return
    
    print()
    spinner("Connecting to Spotify...", 0.5)
    loading_bar("Fetching album data", steps=15, duration=0.8)
    
    album_name, artist_name, tracks = fetch_album_data(album_id)
    
    if not tracks:
        print_error("Could not fetch album data. Check the URL and try again.")
        return
    
    # Show album info
    print_section("Album Info")
    print_info("Album", f"{C.NEON}{album_name}{C.RESET}")
    print_info("Artist", f"{C.CYAN}{artist_name}{C.RESET}")
    print_info("Tracks", f"{len(tracks)} songs")
    
    print_section("Tracklist")
    for i, track in enumerate(tracks, 1):
        print(f"    {C.GRAY}{i:2d}.{C.RESET} {track}")
    
    # Confirm
    print(f"\n  {C.GRAY}Press Enter to download, or 'n' to cancel{C.RESET}")
    choice = input(f"  {C.NEON}▸{C.RESET} ").strip().lower()
    
    if choice == 'n':
        print(f"\n  {C.GRAY}Cancelled.{C.RESET}\n")
        return
    
    # Set folder name: "Artist - Album"
    folder_name = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 
        "downloads", 
        clean_filename(f"{artist_name} - {album_name}")
    )
    print_info("Output", folder_name)
    
    # Download
    print_section("Downloading")
    print()
    
    successful, skipped, failed, elapsed = download_tracks(tracks, folder_name)
    
    # Summary
    print()
    print()
    print_section("Summary")
    print(f"""
    {C.SUCCESS}✓ Downloaded:{C.RESET}  {successful}
    {C.WARN}⊘ Skipped:{C.RESET}     {skipped}
    {C.ERROR}✗ Failed:{C.RESET}      {failed}
    
    {C.GRAY}Time:{C.RESET}          {elapsed:.1f}s
    {C.GRAY}Location:{C.RESET}      {folder_name}
    """)
    
    print_completion_banner(success=(failed == 0))


def mode_track():
    """Handle single track download mode using Spotify track links."""
    print(f"""
  {C.NEON}┌──────────────────────────────────────────────────────────┐{C.RESET}
  {C.NEON}│{C.RESET}  {C.WHITE}Paste a Spotify track link{C.RESET}                            {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}Example:{C.RESET}                                              {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.ICE}https://open.spotify.com/track/4uLU6hMCjMI75M...{C.RESET}      {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}How to get it:{C.RESET}                                       {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}Spotify → Song → Share → Copy link{C.RESET}                   {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                                          {C.NEON}│{C.RESET}
  {C.NEON}└──────────────────────────────────────────────────────────┘{C.RESET}
""")
    
    url = input(f"  {C.NEON}▸{C.RESET} ").strip()
    
    if not url:
        print_error("No URL provided")
        return
    
    track_id = get_track_id(url)
    if not track_id:
        print_error("Invalid Spotify track URL")
        return
    
    print()
    spinner("Connecting to Spotify...", 0.5)
    
    track_data = fetch_track_data(track_id)
    
    if not track_data:
        print_error("Could not fetch track data. Check the URL and try again.")
        return
    
    # Show track info
    print_section("Track Info")
    print_info("Title", f"{C.NEON}{track_data['title']}{C.RESET}")
    print_info("Artist", f"{C.CYAN}{track_data['artist']}{C.RESET}")
    if track_data['album']:
        print_info("Album", f"{C.GRAY}{track_data['album']}{C.RESET}")
    if track_data['cover_url']:
        print_info("Cover Art", f"{C.SUCCESS}Available{C.RESET}")
    
    # Confirm
    print(f"\n  {C.GRAY}Press Enter to download, or 'n' to cancel{C.RESET}")
    choice = input(f"  {C.NEON}▸{C.RESET} ").strip().lower()
    
    if choice == 'n':
        print(f"\n  {C.GRAY}Cancelled.{C.RESET}\n")
        return
    
    # Set folder
    folder_name = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads", "Singles")
    os.makedirs(folder_name, exist_ok=True)
    
    # Download cover art
    print_section("Downloading")
    print()
    
    cover_data = None
    if track_data['cover_url']:
        print(f"  {C.GRAY}Fetching album art...{C.RESET}")
        cover_data = download_cover_art(track_data['cover_url'])
    
    metadata = {
        'title': track_data['title'],
        'artist': track_data['artist'],
        'album': track_data['album']
    }
    
    # Download track
    start_time = time.time()
    result = download_track(track_data['query'], folder_name, cover_data, metadata)
    elapsed = time.time() - start_time
    
    # Show result
    print()
    if result == "success":
        print_success(f"Downloaded: {track_data['artist']} - {track_data['title']}")
        if cover_data:
            print(f"    {C.GRAY}✓ Album art embedded{C.RESET}")
    elif result == "skipped":
        print(f"  {C.WARN}⊘{C.RESET} Track already exists")
    else:
        print_error("Failed to download track")
    
    print(f"\n    {C.GRAY}Time: {elapsed:.1f}s{C.RESET}")
    print(f"    {C.GRAY}Location: {folder_name}{C.RESET}\n")
    
    if result == "success":
        print_completion_banner(success=True)


def mode_artist():
    """Handle artist mode - browse and download albums."""
    print(f"""
  {C.NEON}┌──────────────────────────────────────────────────────────┐{C.RESET}
  {C.NEON}│{C.RESET}  {C.WHITE}Paste a Spotify artist link{C.RESET}                           {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}Example:{C.RESET}                                              {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.ICE}https://open.spotify.com/artist/06HL4z0CvFAx...{C.RESET}      {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                                          {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}How to get it:{C.RESET}                                       {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}  {C.GRAY}Spotify → Artist → Share → Copy link{C.RESET}                 {C.NEON}│{C.RESET}
  {C.NEON}│{C.RESET}                                                          {C.NEON}│{C.RESET}
  {C.NEON}└──────────────────────────────────────────────────────────┘{C.RESET}
""")
    
    url = input(f"  {C.NEON}▸{C.RESET} ").strip()
    
    if not url:
        print_error("No URL provided")
        return
    
    artist_id = get_artist_id(url)
    if not artist_id:
        print_error("Invalid Spotify artist URL")
        return
    
    print()
    spinner("Connecting to Spotify...", 0.5)
    loading_bar("Fetching artist data", steps=15, duration=0.8)
    
    artist_name, albums = fetch_artist_data(artist_id)
    
    if not albums:
        print_error("Could not fetch artist albums. Try pasting an album link directly.")
        return
    
    # Show artist info
    print_section("Artist Info")
    print_info("Artist", f"{C.NEON}{artist_name}{C.RESET}")
    print_info("Albums Found", f"{len(albums)}")
    
    # Show albums
    print_section("Discography")
    for i, album in enumerate(albums, 1):
        print(f"    {C.ELECTRIC}[{i:2d}]{C.RESET} {album['name']}")
    
    # Select album
    print(f"""
  {C.GRAY}Enter album number to download, or 'q' to cancel{C.RESET}
  {C.GRAY}(You can also enter multiple: 1,3,5){C.RESET}
""")
    
    choice = input(f"  {C.NEON}▸{C.RESET} ").strip().lower()
    
    if choice == 'q' or not choice:
        print(f"\n  {C.GRAY}Cancelled.{C.RESET}\n")
        return
    
    # Parse selection
    try:
        selections = [int(x.strip()) for x in choice.split(',')]
        selected_albums = [albums[i-1] for i in selections if 0 < i <= len(albums)]
    except:
        print_error("Invalid selection")
        return
    
    if not selected_albums:
        print_error("No valid albums selected")
        return
    
    # Download each selected album
    for album in selected_albums:
        print()
        print(f"  {C.NEON}━━━ Downloading: {album['name']} ━━━{C.RESET}")
        
        spinner("Fetching album data...", 0.5)
        album_name, _, tracks = fetch_album_data(album['id'])
        
        if not tracks:
            print_error(f"Could not fetch tracks for {album['name']}")
            continue
        
        folder_name = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), 
            "downloads", 
            clean_filename(f"{artist_name} - {album_name}")
        )
        
        print_info("Tracks", f"{len(tracks)} songs")
        print()
        
        successful, skipped, failed, elapsed = download_tracks(tracks, folder_name, album_name=album_name)
        
        print()
        print(f"    {C.SUCCESS}✓{C.RESET} {successful}  {C.WARN}⊘{C.RESET} {skipped}  {C.ERROR}✗{C.RESET} {failed}  {C.GRAY}({elapsed:.1f}s){C.RESET}")
    
    print()
    print_completion_banner(success=True)


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    os.system('clear' if os.name != 'nt' else 'cls')
    
    # Banner
    print_banner()
    
    # Check for command line args
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if 'spotify.com' in arg or 'spotify:' in arg:
            # Direct Spotify URL
            print(f"\n  {C.ICE}Mode: Spotify Playlist{C.RESET}")
            url = arg
            playlist_id = get_playlist_id(url)
            if playlist_id:
                print()
                spinner("Connecting to Spotify...", 0.5)
                loading_bar("Fetching playlist data", steps=15, duration=0.8)
                playlist_name, tracks = fetch_playlist_data(playlist_id)
                if tracks:
                    folder_name = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads", clean_filename(playlist_name))
                    print_section("Downloading")
                    print_info("Playlist", playlist_name)
                    print_info("Tracks", f"{len(tracks)} songs")
                    print()
                    successful, skipped, failed, elapsed = download_tracks(tracks, folder_name)
                    print()
                    print()
                    print_section("Summary")
                    print(f"\n    {C.SUCCESS}✓{C.RESET} {successful}  {C.WARN}⊘{C.RESET} {skipped}  {C.ERROR}✗{C.RESET} {failed}  {C.GRAY}({elapsed:.1f}s){C.RESET}\n")
                    print_completion_banner(success=(failed == 0))
                else:
                    print_error("No tracks found")
            else:
                print_error("Invalid URL")
            return
        else:
            # Assume comma-separated songs
            print(f"\n  {C.ICE}Mode: Manual Search{C.RESET}")
            tracks = [s.strip() for s in arg.split(',') if s.strip()]
            if tracks:
                folder_name = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads", "My Music")
                print_section("Downloading")
                print_info("Tracks", f"{len(tracks)} songs")
                print()
                successful, skipped, failed, elapsed = download_tracks(tracks, folder_name)
                print()
                print()
                print_section("Summary")
                print(f"\n    {C.SUCCESS}✓{C.RESET} {successful}  {C.WARN}⊘{C.RESET} {skipped}  {C.ERROR}✗{C.RESET} {failed}  {C.GRAY}({elapsed:.1f}s){C.RESET}\n")
                print_completion_banner(success=(failed == 0))
            else:
                print_error("No songs provided")
            return
    
    # Interactive mode - show menu
    print_menu()
    
    choice = input(f"  {C.NEON}▸{C.RESET} ").strip().lower()
    
    if choice == '1':
        mode_spotify()
    elif choice == '2':
        mode_album()
    elif choice == '3':
        mode_track()
    elif choice == '4':
        mode_artist()
    elif choice == '5':
        mode_manual()
    elif choice == 'q':
        print(f"\n  {C.GRAY}Goodbye!{C.RESET}\n")
    else:
        print_error("Invalid choice")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        show_cursor()
        print(f"\n\n  {C.GRAY}Cancelled.{C.RESET}\n")
    except Exception as e:
        show_cursor()
        print(f"\n  {C.ERROR}Error:{C.RESET} {e}\n")
