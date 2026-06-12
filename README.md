# Binance Futures Testnet Trading Bot

## Project Overview

This Python application enables order placement on Binance Futures Testnet (USDT-M) using a clean architecture and a CLI interface. It supports MARKET, LIMIT, and STOP_LIMIT orders while validating inputs and logging execution details.

## Features

- MARKET orders
- LIMIT orders
- STOP_LIMIT orders
- BUY and SELL sides
- Environment-based API credential loading
- Command line interface using `argparse`
- Validation with clear error messages
- Structured logging to `logs/trading.log`

## Prerequisites

- Python 3.8+
- Binance Futures Testnet account
- `python-binance` and `python-dotenv`

## Installation Steps

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

For Windows PowerShell, activate the virtual environment as follows:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Binance Futures Testnet Setup Instructions

1. Visit the Binance Futures Testnet portal.
2. Create a test account if needed.
3. Generate API keys on the testnet dashboard.
4. Copy the API key and secret.

## How to Obtain API Keys

Obtain API keys through Binance Futures Testnet account settings. Use the generated key and secret only for testnet trading.

## Environment Variable Setup

Create a `.env` file in the project root based on `.env.example`:

```text
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

## Example CLI Commands

Place a MARKET order:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Place a LIMIT order:

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

Place a STOP_LIMIT order:

```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 95000 --stop-price 94000
```

## Expected Outputs

Example MARKET order output:

```text
# ==================================
ORDER REQUEST SUMMARY

Symbol: BTCUSDT
Side: BUY
Order Type: MARKET
Quantity: 0.001
Price: N/A

# ==================================
ORDER RESPONSE

Order ID: 123456789
Status: NEW
Executed Quantity: 0.000
Average Price: 0.000

Order placed successfully.
```

Example LIMIT order output:

```text
# ==================================
ORDER REQUEST SUMMARY

Symbol: BTCUSDT
Side: SELL
Order Type: LIMIT
Quantity: 0.001
Price: 95000.0

# ==================================
ORDER RESPONSE

Order ID: 987654321
Status: NEW
Executed Quantity: 0.000
Average Price: 0.000

Order placed successfully.
```

## Project Structure Explanation

- `bot/`
  - `client.py`: Binance client wrapper for Futures Testnet orders.
  - `orders.py`: Business logic for order placement and response formatting.
  - `validators.py`: Input validation for symbol, side, order type, quantity, price, and stop price.
  - `logging_config.py`: Logging configuration for file and console output.
  - `exceptions.py`: Custom exceptions for validation and Binance client errors.
- `logs/`
  - `trading.log`: Application log file.
- `cli.py`: Command line entrypoint.
- `.env.example`: Example environment variables.
- `requirements.txt`: Dependency list.
- `.gitignore`: Files and folders to ignore.

## Logging Information

The application logs order requests, Binance API responses, and exception stack traces to `logs/trading.log`. Logging is configured at INFO level.

## Assumptions Made

- The Binance Futures Testnet base URL is configurable through the `Client.FUTURES_URL` property.
- Users will set API credentials via environment variables loaded from `.env`.
- Command line order parameters are validated before sending requests.
- The order response keys are available from Binance and logged for debugging.
