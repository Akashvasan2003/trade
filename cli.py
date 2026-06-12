import argparse
import sys
from typing import Optional

from dotenv import load_dotenv

from bot.logging_config import configure_logging
from bot.orders import place_order
from bot.exceptions import BinanceClientError, ValidationError
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_stop_price,
    validate_symbol,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot CLI")
    parser.add_argument("--symbol", required=True, help="Trading symbol, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument(
        "--type", dest="order_type", required=True,
        help="Order type: MARKET, LIMIT, or STOP_LIMIT",
    )
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Limit price for LIMIT and STOP_LIMIT orders")
    parser.add_argument(
        "--stop-price", type=float, dest="stop_price",
        help="Stop price for STOP_LIMIT orders",
    )
    return parser


def print_order_summary(
    symbol: str, side: str, order_type: str,
    quantity: float, price: Optional[float], stop_price: Optional[float],
) -> None:
    print("==================================")
    print("ORDER REQUEST SUMMARY")
    print("==================================\n")
    print(f"Symbol:     {symbol}")
    print(f"Side:       {side}")
    print(f"Order Type: {order_type}")
    print(f"Quantity:   {quantity}")
    print(f"Price:      {price if price is not None else 'N/A'}")
    if order_type == "STOP_LIMIT":
        print(f"Stop Price: {stop_price if stop_price is not None else 'N/A'}")
    print()


def print_order_response(formatted: dict) -> None:
    print("==================================")
    print("ORDER RESPONSE")
    print("==================================\n")
    print(f"Order ID:          {formatted.get('order_id', 'N/A')}")
    print(f"Status:            {formatted.get('status', 'N/A')}")
    print(f"Executed Quantity: {formatted.get('executed_qty', 'N/A')}")
    print(f"Average Price:     {formatted.get('avg_price', 'N/A')}")
    print()


def main() -> int:
    load_dotenv()
    configure_logging("logs/trading.log")

    parser = build_parser()
    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
        stop_price = validate_stop_price(args.stop_price, order_type)

        print_order_summary(symbol, side, order_type, quantity, price, stop_price)

        response = place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price,
        )

        print_order_response(response)
        if response.get("order_id") and response.get("status"):
            print("Order placed successfully.")
        else:
            print("Order placement failed.")
        return 0

    except ValidationError as exc:
        print(f"Validation error: {exc}")
        return 1
    except BinanceClientError as exc:
        print(f"Order placement failed: {exc}")
        return 1
    except Exception:
        print("An unexpected error occurred. Check logs for details.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
