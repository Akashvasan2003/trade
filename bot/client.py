import os
from typing import Any, Dict

import requests
from dotenv import load_dotenv

from .exceptions import BinanceClientError

load_dotenv()
TESTNET_BASE_URL = os.getenv("BINANCE_FUTURES_URL", "https://testnet.binancefuture.com")


class BinanceClient:
    """Binance Futures Testnet client wrapper."""

    def __init__(self) -> None:
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        if not self.api_key or not self.api_secret:
            raise BinanceClientError("Missing Binance API credentials in environment variables.")
        self.base_url = TESTNET_BASE_URL
        self.headers = {"X-MBX-APIKEY": self.api_key}

    def _post(self, endpoint: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Send a POST request to the Binance Futures API."""
        try:
            params["apiKey"] = self.api_key
            response = requests.post(
                f"{self.base_url}{endpoint}",
                params=params,
                headers=self.headers,
                timeout=10,
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as exc:
            raise BinanceClientError(f"API request failed: {exc}") from exc

    def create_market_order(self, symbol: str, side: str, quantity: float) -> Dict[str, Any]:
        """Place a MARKET order on Binance Futures Testnet."""
        return self._post("/fapi/v1/order", {
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "quantity": quantity,
        })

    def create_limit_order(
        self, symbol: str, side: str, quantity: float, price: float
    ) -> Dict[str, Any]:
        """Place a LIMIT order on Binance Futures Testnet."""
        return self._post("/fapi/v1/order", {
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "quantity": quantity,
            "price": price,
            "timeInForce": "GTC",
        })

    def create_stop_limit_order(
        self, symbol: str, side: str, quantity: float, price: float, stop_price: float
    ) -> Dict[str, Any]:
        """Place a STOP_LIMIT order on Binance Futures Testnet."""
        return self._post("/fapi/v1/order", {
            "symbol": symbol,
            "side": side,
            "type": "STOP",
            "quantity": quantity,
            "price": price,
            "stopPrice": stop_price,
            "timeInForce": "GTC",
        })
