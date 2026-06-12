from __future__ import annotations

from dataclasses import dataclass


ALLOWED_SIDES = {"BUY", "SELL"}
ALLOWED_ORDER_TYPES = {"MARKET", "LIMIT"}


@dataclass(frozen=True)
class OrderRequest:
    symbol: str
    side: str
    order_type: str
    quantity: float
    price: float | None = None


def normalize_symbol(symbol: str) -> str:
    normalized = symbol.strip().upper()
    if not normalized:
        raise ValueError("symbol is required")
    return normalized


def validate_side(side: str) -> str:
    normalized = side.strip().upper()
    if normalized not in ALLOWED_SIDES:
        raise ValueError("side must be BUY or SELL")
    return normalized


def validate_order_type(order_type: str) -> str:
    normalized = order_type.strip().upper()
    if normalized not in ALLOWED_ORDER_TYPES:
        raise ValueError("type must be MARKET or LIMIT")
    return normalized


def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("quantity must be greater than 0")
    return quantity


def validate_price(price: float | None, order_type: str) -> float | None:
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("LIMIT orders require price")
        if price <= 0:
            raise ValueError("price must be greater than 0")
        return price
    return None


def validate_order_request(request: OrderRequest) -> OrderRequest:
    validated_order_type = validate_order_type(request.order_type)
    return OrderRequest(
        symbol=normalize_symbol(request.symbol),
        side=validate_side(request.side),
        order_type=validated_order_type,
        quantity=validate_quantity(request.quantity),
        price=validate_price(request.price, validated_order_type),
    )
