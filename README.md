# InstagramDownloader

A small command-line tool for downloading Instagram media — photos, feed videos, reels, IGTV and albums — using [`instagrapi`](https://github.com/subzeroid/instagrapi).

## Features

- Download one or many posts from URLs (photo, video, reel, IGTV or album).
- Saves each post into its own folder under `temp/<username>/<media_pk>/`.
- Reuses a saved session (`INSTAGRAMsettings.json`) so you don't log in on every run.

## Requirements

- Python 3.10+ (the code uses `match`/`case`)
- An Instagram account session ID

## Installation

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Dependencies are pinned in `requirements.txt` (includes `instagrapi` and `python-decouple`).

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

Pass one or more links as arguments (space-separated):

```bash
python downloader.py "https://www.instagram.com/reel/XXXXXXXXXXX/"
python downloader.py "https://www.instagram.com/reel/AAA/" "https://www.instagram.com/p/BBB/"
```

Or run it without arguments and enter links when prompted, separated by commas:

```bash
python downloader.py
```

```text
Enter one or more Instagram post url (seprate with ',' ): https://www.instagram.com/reel/AAA/,https://www.instagram.com/p/BBB/
```

Each link is downloaded in order, and its saved folder is printed with an index:

```text
0. You can see in /path/to/temp/<username>/<media_pk>
1. You can see in /path/to/temp/<username>/<media_pk>
```

Blank entries are ignored, so trailing commas are fine.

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

If one link fails, the script stops with an error and the remaining links are not processed.

## Notes & caveats

- `INSTAGRAMsettings.json` and `.env` contain live credentials — never commit them. Both are already listed in `.gitignore`.
- If your session expires, delete `INSTAGRAMsettings.json` and run again to re-authenticate.
- Downloading content you don't own may violate Instagram's Terms of Service; use responsibly.

## Project structure

```text
.
├── downloader.py            # CLI entry point and download logic
├── requirements.txt         # Pinned Python dependencies
├── INSTAGRAMsettings.json   # Cached session (auto-generated, gitignored)
├── .env                     # SESSIONID / DOWNLOAD_PATH (gitignored)
└── temp/                    # Downloaded media (gitignored)
```
