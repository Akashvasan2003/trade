import logging
from typing import Any, Dict, Optional

from .client import BinanceClient
from .exceptions import BinanceClientError

logger = logging.getLogger(__name__)


def format_order_response(response: Dict[str, Any]) -> Dict[str, Optional[str]]:
    """Format raw Binance API response into display-friendly dict."""
    return {
        "order_id": str(response.get("orderId", "N/A")),
        "status": response.get("status", "N/A"),
        "executed_qty": str(response.get("executedQty", "N/A")),
        "avg_price": str(response.get("avgPrice", "N/A")),
    }


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None,
) -> Dict[str, Optional[str]]:
    """Place an order on Binance Futures Testnet and return formatted response."""
    client = BinanceClient()

    if order_type == "MARKET":
        logger.info("Placing market order: %s %s %s", symbol, side, quantity)
        response = client.create_market_order(symbol=symbol, side=side, quantity=quantity)

    elif order_type == "LIMIT":
        if price is None:
            raise BinanceClientError("Price is required for LIMIT orders.")
        logger.info("Placing limit order: %s %s %s @ %s", symbol, side, quantity, price)
        response = client.create_limit_order(
            symbol=symbol, side=side, quantity=quantity, price=price
        )

    elif order_type == "STOP_LIMIT":
        if price is None or stop_price is None:
            raise BinanceClientError("Price and stop price are required for STOP_LIMIT orders.")
        logger.info(
            "Placing stop-limit order: %s %s %s @ %s stopPrice=%s",
            symbol, side, quantity, price, stop_price,
        )
        response = client.create_stop_limit_order(
            symbol=symbol, side=side, quantity=quantity, price=price, stop_price=stop_price,
        )

    else:
        raise BinanceClientError(f"Unsupported order type: {order_type}")

    logger.info("Binance API response: %s", response)
    return format_order_response(response)
