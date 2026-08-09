# YT Downloader

A lightweight Windows desktop YouTube downloader built with **Python, CustomTkinter, and yt-dlp**.

Download videos, extract audio as MP3, choose video quality, select a download folder, and download playlists from a simple desktop GUI.

> **Note:** This project is intended for content you have the right to download. Always respect copyright, creator rights, privacy, and the terms of the platform/service you use.

## Features

- Video downloads
- Audio-only MP3 downloads
- Quality options: Best, 1080p, 720p, 480p
- YouTube playlist support
- Download progress, speed, size, and ETA
- Video/audio stream status
- Custom download folder
- Remembers the last selected folder
- Browser selection for browser-session cookies
- Automatic video + audio merging with FFmpeg
- MP3 conversion at 192 kbps
- Download archive to avoid repeated downloads
- Background downloading so the GUI stays responsive
- Built-in activity log
- CustomTkinter theme

## Requirements

- Windows
- Python **3.12.x** (64-bit recommended)
- FFmpeg
- Deno
- A supported browser if browser cookies are used:
  - Chrome
  - Edge
  - Firefox
  - Brave
  - Opera

## Project Files

```text
YT-Downloader/
│
├── yt_downloader.py
├── requirements.txt
├── breeze.json
├── youtube.ico
├── README.md
├── LICENSE
├── .gitignore
│
└── Generated automatically when the app runs:
    ├── config.json
    └── downloaded.txt
```

**Important:** `breeze.json` and `youtube.ico` are required by the current application and should stay in the same folder as `yt_downloader.py`.

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/ShishupalRajpurohit/YT-Downloader.git
cd YT-Downloader
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell does not allow activation, you can still run the application with:

```powershell
.\.venv\Scripts\python.exe .\yt_downloader.py
```

### 3. Install Python dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Install FFmpeg

This project uses `ffmpeg-downloader` to install/manage FFmpeg.

```powershell
ffdl install --add-path
```

Then restart PowerShell.

Check:

```powershell
ffmpeg -version
ffprobe -version
```

If `ffdl` is not recognized:

```powershell
python -m ffmpeg_downloader install --add-path
```

Restart PowerShell after installation.

### 5. Install Deno

Deno is used by modern yt-dlp for JavaScript challenge support.

```powershell
winget install DenoLand.Deno
```

Restart PowerShell and check:

```powershell
deno --version
```

## Run

From the project directory:

```powershell
python .\yt_downloader.py
```

## How to Use

1. Paste a YouTube URL.
2. Choose **Video** or **Audio Only (MP3)**.
3. For video, choose **Best / 1080p / 720p / 480p**.
4. Select the browser if browser-session cookies are needed.
5. Choose the download folder.
6. Click **Download**.
7. Monitor progress from the application window.

For playlists, yt-dlp handles the individual items and the application shows playlist progress where available.

## Updating Dependencies

If the application stops working because a dependency is outdated, first try:

```powershell
python -m pip install --upgrade -r requirements.txt
```

Then run the application again:

```powershell
python .\yt_downloader.py
```

If a newer package version requires a change in the project, update the relevant package version in `requirements.txt`, save the file, and run:

```powershell
python -m pip install -r requirements.txt
```

For example, the current requirements are:

```text
yt-dlp[default]>=2026.01.01
customtkinter>=5.2.2
ffmpeg-downloader>=0.5.2
```

You do **not** need to manually install these packages one by one.

## Troubleshooting

### `ModuleNotFoundError`

Run:

```powershell
python -m pip install -r requirements.txt
```

If the issue remains, update the dependencies:

```powershell
python -m pip install --upgrade -r requirements.txt
```

### `ffmpeg is not recognized`

Run:

```powershell
ffdl install --add-path
```

Then restart PowerShell.

### `deno is not recognized`

Run:

```powershell
winget install DenoLand.Deno
```

Then restart PowerShell.

### Cookie-related error

Make sure:

- The selected browser is installed.
- The browser is completely closed before the download starts.
- You selected the correct browser in the application.

**Never upload or share browser cookies, browser profile databases, or authentication/session data.**

### Theme error involving `breeze.json`

Make sure this file is beside `yt_downloader.py`:

```text
breeze.json
```

### Icon error involving `youtube.ico`

Make sure this file is beside `yt_downloader.py`:

```text
youtube.ico
```

The current application loads it during startup.

## Generated Files

The application may create:

```text
config.json
```

Stores the last selected download folder.

```text
downloaded.txt
```

Used by yt-dlp as the download archive.

These files are ignored by Git and should not be committed.

## Responsible Use

This software is provided for legitimate and authorized downloading only.

Users are responsible for ensuring that their use of the software complies with applicable laws, copyright rules, privacy requirements, and the terms of the websites/services they access.

The developer does **not** take responsibility for misuse of this software, downloaded content, or any violation caused by a user's use of the application.

Browser cookies and other authentication data are private credentials. Do not export, share, publish, or commit them.

## License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for the full license text.

## Disclaimer

This project is provided **"AS IS"**, without warranty of any kind. The developer does not guarantee that the application will always work with third-party services, websites, APIs, browsers, or future versions of its dependencies.

Third-party services and their availability, functionality, and terms are outside the developer's control.
