# Telegram Save Restricted Bot

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10+-blue?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/license-GPL%20v3-green?style=flat-square" />
  <img src="https://img.shields.io/badge/powered%20by-Pyrogram-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/platform-Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white" />
  <img src="https://img.shields.io/badge/docker-ready-2496ED?style=flat-square&logo=docker&logoColor=white" />
</p>

<p align="center">
  Save messages from Telegram channels and groups that have <strong>forwarding/saving restricted</strong> —<br>
  content you can view in Telegram but cannot forward, download, or save normally.
</p>

---

## How it works

Telegram's save restriction blocks the forward button but not the actual message bytes. This bot logs in as a Telegram user via [Pyrogram](https://github.com/pyrogram/pyrogram), reads the message, and re-uploads it to you through the bot — bypassing the restriction entirely.

```
Restricted channel / group
          │
          ▼
 User session (Pyrogram v2)
          │  reads message bytes
          ▼
   Bot re-uploads to you
          │
     ┌────┴────┐
     ▼         ▼
  /single    /batch
 (one link)  (range of links)
```

Supports every content type Telegram can send: documents, photos, videos, audio, voice notes, stickers, and text.

---

## Features

| Feature | Details |
|---|---|
| **Save restricted content** | Copies messages from no-forward channels and groups |
| **Bulk batch** | Process hundreds of message links in one `/batch` command |
| **Private channel access** | Login with your phone number to access private channels |
| **Custom bot** | Add your own bot token with `/setbot` for 2 GB+ uploads |
| **4 GB uploads** | Optional Telethon session string unlocks large file uploads |
| **yt-dlp integration** | Download from YouTube, Instagram, Twitter, Facebook and 100+ sites |
| **Rename and caption** | Custom filenames and captions on every file |
| **Custom thumbnails** | Set your own video thumbnails |
| **AES-128 encryption** | Session data encrypted at rest in MongoDB |
| **Premium tiers** | Daily/weekly/monthly plans with configurable limits |
| **Multi-platform deploy** | Docker, Heroku, Render, Koyeb, or plain VPS |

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
| `/settings` | Customize captions, thumbnails, word filters |
| `/dl` | Download video from YouTube / Instagram / etc. |
| `/adl` | Download audio only |
| `/session` | Generate a Pyrogram v2 session string |
| `/plan` | View premium plans |
| `/status` | Check your current plan |
| `/transfer` | Gift your premium to another user |
| `/stats` | Bot usage statistics (owner only) |
| `/add` | Grant premium to a user (owner only) |
| `/rem` | Revoke premium from a user (owner only) |
| `/cancel` | Stop an ongoing batch operation |

---

## Setup

### 1. Get credentials

| Credential | Where |
|---|---|
| `API_ID` and `API_HASH` | [my.telegram.org/auth](https://my.telegram.org/auth) |
| `BOT_TOKEN` | [@BotFather](https://t.me/botfather) on Telegram |
| `OWNER_ID` | Send `/info` to [@missrose_bot](https://t.me/missrose_bot) |
| `LOG_GROUP` | Forward any message to [@userinfobot](https://t.me/userinfobot) to get a group/channel ID |
| `MASTER_KEY` + `IV_KEY` | Generate at [@v3saverbot](https://t.me/v3saverbot) — encrypts stored sessions |

### 2. Configure

```bash
cp .env.example .env
nano .env   # fill in the values above
```

### 3. Install and run

```bash
pip3 install -r requirements.txt
python3 main.py
```

Background (keep running after SSH disconnect):

```bash
screen -S savebot
python3 main.py
# Detach: Ctrl+A then Ctrl+D   |   Reattach: screen -r savebot
```

---

## Docker

```bash
cp .env.example .env
# Edit .env
docker compose up -d
```

---

## Deploy options

<details>
<summary><b>Heroku</b></summary>

1. Fork this repo.
2. Connect the fork to a new Heroku app.
3. Add all variables from `.env.example` under **Settings → Config Vars**.
4. Deploy from the **Deploy** tab.

</details>

<details>
<summary><b>Render / Koyeb</b></summary>

1. Fork and push to your GitHub.
2. Create a new web service, select **Dockerfile** as the build type.
3. Add env variables and deploy.

</details>

---

## MongoDB (recommended)

Without MongoDB, user sessions are in-memory and lost on restart. With it, sessions persist across restarts and users do not need to log in again.

Get a free cluster at [mongodb.com/atlas](https://www.mongodb.com/atlas) and set:

```
MONGO_DB=mongodb+srv://user:password@cluster.mongodb.net/
```

---

## 4 GB uploads

Telegram bots are limited to 2 GB by default. To unlock 4 GB, generate a Pyrogram v2 session string and set it as `STRING` in `.env`:

```python
from pyrogram import Client
import asyncio

async def main():
    async with Client("session", api_id=YOUR_API_ID, api_hash="YOUR_API_HASH") as app:
        print(await app.export_session_string())

asyncio.run(main())
```

---

## yt-dlp cookies

For age-restricted or login-required content, export cookies from your browser in Netscape format (use a "Get cookies.txt" extension), then paste the content into `YT_COOKIES` or `INSTA_COOKIES` in your `.env`.

---

## Security notes

- **Never commit `.env`** — it is in `.gitignore`
- Session data is AES-128 encrypted when `MASTER_KEY` and `IV_KEY` are set
- Use a dedicated MongoDB database, not shared
- Run the bot as a non-root user on VPS

---

## Contributing

Pull requests are welcome. For large changes, open an issue first so we can agree on the direction.

---

## Credits

Based on [devgaganin/Save-Restricted-Content-Bot-V2](https://github.com/devgaganin/Save-Restricted-Content-Bot-V2) by **[@devgaan](https://github.com/devgaganin)** and the TEAM SPY contributors.

---

## License

[GNU General Public License v3.0](LICENSE)

This is a derivative of devgaganin's Save-Restricted-Content-Bot-V2 (GPL v3). All modifications are released under the same license.
