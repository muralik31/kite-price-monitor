"""Command line entry point for the price monitor."""

from __future__ import annotations

import time

from .auth_exchange import get_kite_client
from .config import load_watchlist
from .notifiers import send_slack_message, send_telegram_message


def run_once() -> None:
    """Load the watchlist and send a notification for each symbol.

    This serves as a tiny demonstration of how the various modules fit
    together in this repository skeleton. A real implementation would
    subscribe to price feeds and perform more complex monitoring.
    """

    symbols, mode, _gap = load_watchlist()
    client = get_kite_client()
    for symbol in symbols:
        msg = f"Monitoring {symbol} in {mode} mode using {client.api_key}"
        send_slack_message(msg)
        send_telegram_message(msg)


if __name__ == "__main__":
    while True:
        run_once()
        time.sleep(60)
