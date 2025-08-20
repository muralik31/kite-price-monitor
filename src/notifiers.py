"""Notification utilities for sending alerts to various services."""

from __future__ import annotations

import json
import urllib.parse
import urllib.request

from .config import SLACK_WEBHOOK_URL, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID


def send_slack_message(text: str) -> bool:
    """Send *text* to the configured Slack webhook.

    Returns ``True`` on success, ``False`` if no webhook is configured.
    """
    if not SLACK_WEBHOOK_URL:
        return False

    data = json.dumps({"text": text}).encode("utf-8")
    req = urllib.request.Request(
        SLACK_WEBHOOK_URL,
        data=data,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req):
        pass
    return True


def send_telegram_message(text: str) -> bool:
    """Send *text* to the configured Telegram chat.

    Returns ``True`` on success, ``False`` if credentials are missing.
    """
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        return False
    url = (
        f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        f"?chat_id={TELEGRAM_CHAT_ID}&text="
        f"{urllib.parse.quote(text)}"
    )
    with urllib.request.urlopen(url):
        pass
    return True
