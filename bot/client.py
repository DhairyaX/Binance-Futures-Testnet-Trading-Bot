from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from binance.client import Client
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOTENV_PATH = PROJECT_ROOT / ".env"


@dataclass(frozen=True)
class BinanceCredentials:
    api_key: str
    api_secret: str


def load_credentials() -> BinanceCredentials:
    load_dotenv(dotenv_path=DOTENV_PATH)

    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    if not api_key or not api_secret:
        raise ValueError("API_KEY and API_SECRET must be set in .env")

    return BinanceCredentials(api_key=api_key, api_secret=api_secret)


def create_futures_client() -> Client:
    credentials = load_credentials()
    client = Client(
        credentials.api_key,
        credentials.api_secret,
        testnet=True,
        ping=False,
    )
    client.FUTURES_URL = client.FUTURES_TESTNET_URL
    return client
