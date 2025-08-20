import os
from dotenv import load_dotenv
import yaml

load_dotenv()

KITE_API_KEY     = os.getenv("KITE_API_KEY")
KITE_API_SECRET  = os.getenv("KITE_API_SECRET")
KITE_ACCESS_TOKEN= os.getenv("KITE_ACCESS_TOKEN", "")

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID   = os.getenv("TELEGRAM_CHAT_ID", "")
SLACK_WEBHOOK_URL  = os.getenv("SLACK_WEBHOOK_URL", "")

def load_watchlist(path="config/watchlist.yaml"):
    with open(path, "r") as f:
        cfg = yaml.safe_load(f)
    symbols = cfg.get("symbols", [])
    mode = cfg.get("stream_mode", "LTP").upper()
    min_gap = int(cfg.get("min_alert_interval_sec", 300))
    return symbols, mode, min_gap
