from __future__ import annotations

import argparse
import json
from typing import Any

from binance.exceptions import BinanceAPIException, BinanceOrderException, BinanceRequestException

from bot.client import create_futures_client
from bot.logging_config import configure_logging
from bot.orders import submit_futures_order, summarize_order_request
from bot.validators import OrderRequest, validate_order_request


logger = configure_logging()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )
    parser.add_argument("--symbol", required=True, help="Trading symbol, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")
    return parser.parse_args()


def print_json(title: str, payload: Any) -> None:
    print(title)
    print(json.dumps(payload, indent=2, sort_keys=True, default=str))


def main() -> int:
    args = parse_args()

    try:
        request = validate_order_request(
            OrderRequest(
                symbol=args.symbol,
                side=args.side,
                order_type=args.order_type,
                quantity=args.quantity,
                price=args.price,
            )
        )

        summary = summarize_order_request(request)
        print("Order request summary:")
        print(summary)
        logger.info("Order request: %s", summary)

        client = create_futures_client()
        response = submit_futures_order(client, request)

        print_json("Order response:", response)
        logger.info("Order response: %s", response)
        print("Order placed successfully.")
        return 0

    except ValueError as exc:
        logger.error("Validation error: %s", exc)
        print(f"Order failed: {exc}")
        return 1
    except (BinanceAPIException, BinanceOrderException) as exc:
        logger.error("Binance API error: %s", exc)
        print(f"Order failed: Binance API error: {exc}")
        return 1
    except BinanceRequestException as exc:
        logger.error("Binance request error: %s", exc)
        print(f"Order failed: network or request error: {exc}")
        return 1
    except OSError as exc:
        logger.error("Network or system error: %s", exc)
        print(f"Order failed: network error: {exc}")
        return 1
    except Exception as exc:
        logger.exception("Unexpected error")
        print(f"Order failed: unexpected error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
