# InstagramDownloader

A small command-line tool for downloading Instagram media — photos, feed videos, reels, IGTV and albums — using [`instagrapi`](https://github.com/subzeroid/instagrapi).

## Features

- Download a single post from a URL (photo, video, reel, IGTV or album).
- Saves each post into its own folder under `temp/<username>/<media_pk>/`.
- Reuses a saved session (`INSTAGRAMsettings.json`) so you don't log in on every run.

## Requirements

- Python 3.10+ (the code uses `match`/`case`)
- An Instagram account session ID

## Installation

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install instagrapi python-decouple
```

## Configuration

Create a `.env` file in the project root:

```env
SESSIONID=<your_instagram_sessionid>
DOWNLOAD_PATH=./temp
```

| Variable        | Required | Default  | Description                                  |
| --------------- | -------- | -------- | -------------------------------------------- |
| `SESSIONID`     | yes      | —        | Instagram `sessionid` cookie value.          |
| `DOWNLOAD_PATH` | no       | `./temp` | Where downloaded media is saved.             |

### Getting your `sessionid`

1. Log in to Instagram in a browser.
2. Open DevTools → Application/Storage → Cookies → `https://www.instagram.com`.
3. Copy the `sessionid` cookie value into `.env`.

On first run the script logs in with the session ID and writes `INSTAGRAMsettings.json`. Subsequent runs load that file instead.

## Usage

Pass the link as an argument:

```bash
python downloader.py "https://www.instagram.com/reel/XXXXXXXXXXX/"
```

Or run it without arguments and enter the link when prompted:

```bash
python downloader.py
```

```text
Enter a Instagram post url ( link ) : https://www.instagram.com/reel/XXXXXXXXXXX/
```

When it finishes it prints the folder where the media was saved:

```text
You can see in /path/to/temp/<username>/<media_pk>
```

### Output layout

```text
temp/
└── <username>/
    └── <media_pk>/
        └── <username>_<media_pk>.mp4   # or .jpg for photos
```

## Supported media

| `media_type` | Description | Product types        |
| ------------ | ----------- | -------------------- |
| `1`          | Photo       | —                    |
| `2`          | Video       | `feed`, `igtv`, `clips` (reels) |
| `8`          | Album       | —                    |

Other media types are reported as unsupported.

## Notes & caveats

- `INSTAGRAMsettings.json` and `.env` contain live credentials — never commit them. Both are already listed in `.gitignore`.
- If your session expires, delete `INSTAGRAMsettings.json` and run again to re-authenticate.
- Downloading content you don't own may violate Instagram's Terms of Service; use responsibly.

## Project structure

```text
.
├── downloader.py            # CLI entry point and download logic
├── INSTAGRAMsettings.json   # Cached session (auto-generated, gitignored)
├── .env                     # SESSIONID / DOWNLOAD_PATH (gitignored)
└── temp/                    # Downloaded media (gitignored)
```
