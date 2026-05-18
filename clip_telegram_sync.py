#!/usr/bin/env python3
"""clip‑telegram‑sync – clipboard watcher that pushes updates to Telegram.

Rapid scaffolding, instant CI‑style config via env vars, and Telegram alerts.
"""

import os
import sys
import time
import json
from urllib import request, parse

try:
    import pyperclip
except ImportError:
    sys.stderr.write("Error: pyperclip not installed. Run 'pip install pyperclip' and retry.\n")
    sys.exit(1)

# ---------- Configuration ----------
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
POLL_INTERVAL = float(os.getenv("CLIP_POLL_INTERVAL", "0.5"))

if not BOT_TOKEN or not CHAT_ID:
    sys.stderr.write("Error: TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID must be set in the environment.\n")
    sys.exit(1)

API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

def send_to_telegram(text: str) -> None:
    """POST the given text to the configured Telegram chat."""
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "disable_web_page_preview": True,
    }
    data = parse.urlencode(payload).encode()
    try:
        with request.urlopen(API_URL, data=data) as resp:
            resp_data = resp.read().decode()
            # Optional: parse response for debugging
            _ = json.loads(resp_data)
    except Exception as e:
        sys.stderr.write(f"[!] Failed to send message: {e}\n")

def main() -> None:
    last_clip = None
    print("[+] clip‑telegram‑sync started. Watching clipboard… (Ctrl+C to stop)")
    try:
        while True:
            try:
                cur_clip = pyperclip.paste()
            except Exception as e:
                sys.stderr.write(f"[!] Clipboard read error: {e}\n")
                cur_clip = None

            if cur_clip and cur_clip != last_clip:
                print(f"[>] New clipboard content detected ({len(cur_clip)} chars)")
                send_to_telegram(cur_clip)
                last_clip = cur_clip
            time.sleep(POLL_INTERVAL)
    except KeyboardInterrupt:
        print("\n[+] Exiting gracefully.")

if __name__ == "__main__":
    main()
