# Telegram Save Restricted Bot

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10+-blue?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/license-GPL%20v3-green?style=flat-square" />
  <img src="https://img.shields.io/badge/powered%20by-Pyrogram-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/platform-Telegram-26A5E4?style=flat-square&logo=telegram" />
</p>

<p align="center">
  Save messages from Telegram channels and groups that have <strong>forwarding/saving restricted</strong> —<br>
  content you can view in Telegram but cannot forward, download, or save normally.
</p>

---

## How It Works

Telegram's save restriction prevents forwarding messages from certain channels and groups. This bot works around it by logging in as a user (via Pyrogram) and re-uploading the content to you directly.

```
Restricted channel/group
        │
        ▼
  User session (Pyrogram)
        │  reads message bytes
        ▼
  Bot re-uploads to you
        │
        ├─► Single message  (/single)
        └─► Bulk batch      (/batch)
```

Supports: documents, photos, videos, audio, voice notes, stickers, and text — anything Telegram can send.

---

## Features

| Feature | Details |
|---|---|
| **Save restricted content** | Forwards messages from no-forward channels and groups |
| **Bulk batch** | Process hundreds of links in one go with `/batch` |
| **Private channel access** | Login with phone number to access private channels |
| **Custom bot** | Add your own bot token with `/setbot` |
| **4GB uploads** | Optional Telethon session string for large files |
| **yt-dlp integration** | Download videos from YouTube, Instagram, Twitter, Facebook |
| **Rename files** | Custom captions and filenames |
| **Custom thumbnails** | Set your own video thumbnails |
| **Premium system** | Tiered access with daily/weekly/monthly plans |
| **Encryption** | 128-bit AES encryption for stored session data |
| **MongoDB sessions** | Persistent user sessions across restarts |

---

## Commands

| Command | Description |
|---|---|
| `/start` | Start the bot |
| `/login` | Authenticate with your Telegram account |
| `/logout` | Remove your session |
| `/single` | Save a single message by link |
| `/batch` | Bulk save a range of messages |
| `/setbot` | Add your own bot token |
| `/rembot` | Remove your custom bot |
| `/settings` | Customize captions, thumbnails, filters |
| `/dl` | Download video from YouTube/Instagram/etc. |
| `/adl` | Download audio only |
| `/plan` | View premium plans |
| `/status` | Check your current plan |
| `/session` | Generate a Pyrogram v2 session string |
| `/stats` | Bot usage statistics (owner only) |
| `/add` | Grant premium to a user (owner only) |
| `/rem` | Revoke premium from a user (owner only) |
| `/transfer` | Gift your premium to another user |
| `/cancel` | Stop an ongoing batch operation |

---

## Setup

### Prerequisites

```bash
sudo apt update
sudo apt install -y python3-pip ffmpeg git
pip3 install -r requirements.txt
```

### Configuration

Copy the example env file and fill in your values:

```bash
cp .env.example .env
nano .env
```

**Required variables:**

| Variable | Where to get it |
|---|---|
| `API_ID` | [my.telegram.org/auth](https://my.telegram.org/auth) |
| `API_HASH` | [my.telegram.org/auth](https://my.telegram.org/auth) |
| `BOT_TOKEN` | [@BotFather](https://t.me/botfather) on Telegram |
| `OWNER_ID` | Send `/info` to [@missrose_bot](https://t.me/missrose_bot) |
| `LOG_GROUP` | Forward a message to [@userinfobot](https://t.me/userinfobot) |

**Encryption keys** (optional but recommended):

Generate `MASTER_KEY` and `IV_KEY` at [@v3saverbot](https://t.me/v3saverbot) on Telegram. These encrypt user session data stored in MongoDB.

### Run

```bash
python3 main.py
```

To run in background with screen:

```bash
screen -S savebot
python3 main.py
# Detach: Ctrl+A then Ctrl+D
# Reattach: screen -r savebot
```

---

## Deployment

<details>
<summary><b>Deploy with Docker</b></summary>

```bash
cp .env.example .env
# Edit .env with your values
docker-compose up -d
```

The `docker-compose.yml` mounts `.env` as environment variables automatically.

</details>

<details>
<summary><b>Deploy on Heroku</b></summary>

1. Fork this repo.
2. Create a Heroku app and link your GitHub fork.
3. Set all required variables under **Settings → Config Vars**.
4. Deploy from the **Deploy** tab.

</details>

<details>
<summary><b>Deploy on Render / Koyeb</b></summary>

1. Fork and push to your GitHub.
2. Create a new web service on [render.com](https://render.com) or [koyeb.com](https://app.koyeb.com).
3. Select `Dockerfile` as the build type.
4. Add environment variables from `.env.example`.
5. Deploy.

</details>

---

## MongoDB (recommended)

Without MongoDB, user sessions are stored in memory and lost on restart. With it, sessions persist and users don't need to log in again.

Get a free cluster at [mongodb.com/atlas](https://www.mongodb.com/atlas) and set the `MONGO_DB` env var to your connection string:

```
MONGO_DB=mongodb+srv://user:password@cluster.mongodb.net/
```

---

## 4GB File Uploads

By default Telegram bots are limited to 2GB uploads. To unlock 4GB, generate a user session string and set `STRING` in your `.env`:

```bash
python3 -c "
from pyrogram import Client
import asyncio
async def main():
    async with Client('session', api_id=YOUR_API_ID, api_hash='YOUR_API_HASH') as app:
        print(await app.export_session_string())
asyncio.run(main())
"
```

---

## yt-dlp Cookies

For downloading age-restricted or login-required content:

1. Install a browser extension that exports cookies in Netscape format (e.g. "Get cookies.txt")
2. Export cookies from YouTube or Instagram
3. Paste the cookie content into `YT_COOKIES` or `INSTA_COOKIES` in your `.env`

---

## Security

- **Never commit `.env`** — it is listed in `.gitignore`
- Session data is encrypted at rest using AES-128 when `MASTER_KEY` and `IV_KEY` are set
- Use a dedicated MongoDB database, not a shared one
- Run the bot under a non-root user on VPS

---

## Credits

This project is a fork of [devgaganin/Save-Restricted-Content-Bot-V2](https://github.com/devgaganin/Save-Restricted-Content-Bot-V2) by **[@devgaan](https://github.com/devgaganin)** and the TEAM SPY contributors.

---

## License

[GNU General Public License v3.0](LICENSE)

This project is a derivative work of devgaganin's Save-Restricted-Content-Bot-V2 (GPL v3). All modifications are also released under GPL v3.
