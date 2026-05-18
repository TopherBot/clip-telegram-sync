# clip‑telegram‑sync

## Overview
A lightweight, single‑file Python script that monitors your clipboard and pushes new text entries to a Telegram chat in real‑time. Ideal for developers who love instant scaffolding, quick‑action execution, and love getting Telegram alerts the moment something changes.

## Features
- **Zero‑dependency** (uses only the standard library and `pyperclip`).
- Works on Windows, macOS, and Linux.
- Configurable via environment variables for quick CI‑style provisioning.
- Minimal footprint – just one script and a short README.

## Setup
1. Install the required Python package:
   ```bash
   pip install pyperclip
   ```
2. Create a Telegram Bot (talk to @BotFather) and obtain the `BOT_TOKEN`.
3. Get your target chat ID (you can use @userinfobot). 
4. Export the following environment variables:
   ```bash
   export TELEGRAM_BOT_TOKEN="<your-bot-token>"
   export TELEGRAM_CHAT_ID="<your-chat-id>"
   ```
5. Run the script:
   ```bash
   python clip_telegram_sync.py
   ```

## Usage
- The script polls the clipboard every 0.5 seconds.
- When a change is detected, the new text is sent to the configured Telegram chat.
- Press `Ctrl+C` to stop.

## License
MIT – see the LICENSE file in the repository (if you expand this project).
