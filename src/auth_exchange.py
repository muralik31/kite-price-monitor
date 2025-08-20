"""Helpers for authenticating with the trading exchange.

This module exposes a ``get_kite_client`` function that returns a simple
placeholder client using credentials loaded by :mod:`config`.
"""

from dataclasses import dataclass

from .config import KITE_API_KEY, KITE_ACCESS_TOKEN


@dataclass
class KiteClient:
    """Very small stand-in for the real KiteConnect client."""

    api_key: str
    access_token: str


def get_kite_client() -> KiteClient:
    """Return an authenticated :class:`KiteClient` instance.

    The real project would create an instance of ``KiteConnect`` here.
    For the purposes of this repository skeleton we just ensure the
    credentials are present and return a lightweight dataclass.
    """

    if not KITE_API_KEY or not KITE_ACCESS_TOKEN:
        raise RuntimeError("Kite credentials not configured")
    return KiteClient(api_key=KITE_API_KEY, access_token=KITE_ACCESS_TOKEN)
