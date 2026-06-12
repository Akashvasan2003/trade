"""
Mock Binance Futures API Server
Mimics https://testnet.binancefuture.com for local testing.
Run this first, then run cli.py in a separate terminal.
"""

import random
import time
from flask import Flask, request, jsonify

app = Flask(__name__)

MARKET_PRICES = {
    "BTCUSDT": 43250.50,
    "ETHUSDT": 2650.75,
    "BNBUSDT": 420.30,
}


def get_price(symbol: str) -> float:
    base = MARKET_PRICES.get(symbol.upper(), 100.0)
    # small random fluctuation to simulate live price
    return round(base + random.uniform(-50, 50), 2)


@app.route("/fapi/v1/order", methods=["POST"])
def create_order():
    symbol = request.args.get("symbol", "BTCUSDT").upper()
    side = request.args.get("side", "BUY").upper()
    order_type = request.args.get("type", "MARKET").upper()
    quantity = request.args.get("quantity", "0.001")
    price = request.args.get("price")
    stop_price = request.args.get("stopPrice")

    order_id = random.randint(100_000_000, 999_999_999)
    current_price = get_price(symbol)
    timestamp = int(time.time() * 1000)

    if order_type == "MARKET":
        data = {
            "orderId": order_id,
            "symbol": symbol,
            "status": "FILLED",
            "side": side,
            "type": order_type,
            "origQty": quantity,
            "executedQty": quantity,
            "avgPrice": str(current_price),
            "price": str(current_price),
            "timeInForce": "GTC",
            "updateTime": timestamp,
        }
    elif order_type in ("LIMIT", "STOP"):
        data = {
            "orderId": order_id,
            "symbol": symbol,
            "status": "NEW",
            "side": side,
            "type": order_type,
            "origQty": quantity,
            "executedQty": "0.000",
            "avgPrice": "0.000",
            "price": price or str(current_price),
            "stopPrice": stop_price or "0.000",
            "timeInForce": "GTC",
            "updateTime": timestamp,
        }
    else:
        return jsonify({"code": -1100, "msg": f"Unsupported order type: {order_type}"}), 400

    print(f"[MOCK SERVER] {order_type} {side} {symbol} qty={quantity} -> orderId={order_id}")
    return jsonify(data)


@app.route("/fapi/v1/ping", methods=["GET"])
def ping():
    return jsonify({})


@app.route("/fapi/v1/time", methods=["GET"])
def server_time():
    return jsonify({"serverTime": int(time.time() * 1000)})


if __name__ == "__main__":
    print("=" * 50)
    print("  Binance Futures Mock Server Running")
    print("  URL: http://localhost:8000")
    print("  Endpoints: POST /fapi/v1/order")
    print("=" * 50)
    app.run(host="0.0.0.0", port=8000, debug=False)
