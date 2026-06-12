from __future__ import annotations

from dataclasses import asdict
from typing import Any

from binance.client import Client

from .validators import OrderRequest


def build_order_payload(request: OrderRequest) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "symbol": request.symbol,
        "side": request.side,
        "type": request.order_type,
        "quantity": str(request.quantity),
    }

    if request.order_type == "LIMIT":
        payload["price"] = str(request.price)
        payload["timeInForce"] = "GTC"

    return payload


def submit_futures_order(client: Client, request: OrderRequest) -> dict[str, Any]:
    payload = build_order_payload(request)
    response = client.futures_create_order(**payload)
    return response


def summarize_order_request(request: OrderRequest) -> str:
    details = asdict(request)
    parts = [
        f"symbol={details['symbol']}",
        f"side={details['side']}",
        f"type={details['order_type']}",
        f"quantity={details['quantity']}",
    ]
    if details["price"] is not None:
        parts.append(f"price={details['price']}")
    return ", ".join(parts)
