from typing import Optional

from .exceptions import ValidationError

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LIMIT"}


def validate_symbol(symbol: Optional[str]) -> str:
    """Validate trading symbol is not empty."""
    if not symbol or not symbol.strip():
        raise ValidationError("Symbol cannot be empty.")
    return symbol.strip().upper()


def validate_side(side: Optional[str]) -> str:
    """Validate order side is BUY or SELL."""
    if not side or not side.strip():
        raise ValidationError("Side must be provided as BUY or SELL.")
    normalized = side.strip().upper()
    if normalized not in VALID_SIDES:
        raise ValidationError("Side must be BUY or SELL.")
    return normalized


def validate_order_type(order_type: Optional[str]) -> str:
    """Validate order type is MARKET, LIMIT, or STOP_LIMIT."""
    if not order_type or not order_type.strip():
        raise ValidationError("Order type must be MARKET, LIMIT, or STOP_LIMIT.")
    normalized = order_type.strip().upper()
    if normalized not in VALID_ORDER_TYPES:
        raise ValidationError("Order type must be MARKET, LIMIT, or STOP_LIMIT.")
    return normalized


def validate_quantity(quantity: Optional[float]) -> float:
    """Validate quantity is greater than zero."""
    if quantity is None:
        raise ValidationError("Quantity must be provided and greater than zero.")
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")
    return quantity


def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    """Validate price is required and positive for LIMIT and STOP_LIMIT orders."""
    if order_type in {"LIMIT", "STOP_LIMIT"}:
        if price is None:
            raise ValidationError("Price must be supplied for LIMIT and STOP_LIMIT orders.")
        if price <= 0:
            raise ValidationError("Price must be greater than zero.")
        return price
    return None


def validate_stop_price(stop_price: Optional[float], order_type: str) -> Optional[float]:
    """Validate stop price is required and positive for STOP_LIMIT orders."""
    if order_type == "STOP_LIMIT":
        if stop_price is None:
            raise ValidationError("Stop price must be supplied for STOP_LIMIT orders.")
        if stop_price <= 0:
            raise ValidationError("Stop price must be greater than zero.")
        return stop_price
    return None
