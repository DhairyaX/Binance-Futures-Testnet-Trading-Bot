# Binance Futures Testnet Trading Bot

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Binance](https://img.shields.io/badge/Binance-Testnet-yellow)
![CLI](https://img.shields.io/badge/Application-CLI-green)
![Logging](https://img.shields.io/badge/Logging-Enabled-success)


## Overview

Binance Futures Testnet Trading Bot is a Python command-line application built for Binance Futures Testnet (USDT-M) order placement and basic trade execution workflows. The project demonstrates a production-style structure for placing MARKET and LIMIT orders, supports both BUY and SELL operations, validates user input before submission, and records request and response activity through structured logging.

The application is intentionally modular. Core responsibilities are separated into dedicated modules for client initialization, order construction, input validation, and logging setup. This makes the code easier to maintain, test, and extend while keeping the command-line entry point simple and focused.

## Features

- Binance Futures Testnet integration
- MARKET orders
- LIMIT orders
- BUY and SELL support
- Command-line interface
- Input validation
- Structured logging
- Error handling
- Modular architecture

## Project Structure

```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── logs/
│   └── trading.log
├── .gitignore
├── cli.py
├── README.md
└── requirements.txt
```

## Prerequisites

- Python 3.x
- Binance Futures Testnet account
- Testnet API Key and Secret

## Installation

1. Clone the repository:

```powershell
git clone <repository-url>
cd trading_bot
```

2. Create a virtual environment:

```powershell
python -m venv venv
```

3. Activate the virtual environment:

```powershell
venv\Scripts\Activate.ps1
```

If PowerShell execution policy prevents activation, run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

4. Install dependencies:

```powershell
pip install -r requirements.txt
```

5. Configure the `.env` file in the project root:

```env
API_KEY=<BINANCE_TESTNET_API_KEY>
API_SECRET=<BINANCE_TESTNET_API_SECRET>
```

## Environment Variables

The application loads credentials from `.env` so secrets are not hardcoded in source control.

```env
API_KEY=<BINANCE_TESTNET_API_KEY>
API_SECRET=<BINANCE_TESTNET_API_SECRET>
```

- `API_KEY` is the Binance Futures Testnet public API key used to identify your account.
- `API_SECRET` is the Binance Futures Testnet secret key used to sign authenticated requests.

## Usage

### MARKET Order Example

```powershell
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order Example

```powershell
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000
```

## Example Output

```text
Order Request Summary
---------------------
Symbol: BTCUSDT
Side: BUY
Order Type: MARKET
Quantity: 0.001

Order Response
--------------
Order ID: 15032313902
Status: NEW
Symbol: BTCUSDT

Order placed successfully.
```

## Logging

Logs provide traceability for submitted orders and simplify debugging of API and validation errors.

The application writes all operational logs to `logs/trading.log`. Logging is designed to capture three key event categories:

- request logging for outgoing order payloads
- response logging for Binance API results
- error logging for validation failures, API failures, and request failures

Sample log entry:

```text
2026-06-12 10:30:45 | INFO | trading_bot | Order request: symbol=BTCUSDT, side=BUY, type=MARKET, quantity=0.001
```

## Validation Rules

The bot validates every order request before sending it to Binance Futures Testnet:

- `symbol` is required
- `side` must be BUY or SELL
- `type` must be MARKET or LIMIT
- `quantity` must be greater than 0
- `price` is required for LIMIT orders

## Error Handling

The application handles failures gracefully and returns a non-zero exit code when an order cannot be submitted successfully.

- Invalid input handling rejects malformed or incomplete CLI arguments before the API call is made.
- Binance API exceptions are caught and reported when the exchange returns a trading error.
- Network/request failures are handled to cover connectivity problems, timeout conditions, and invalid responses.

## Assumptions

- The user has already created a Binance Futures Testnet account and generated valid API credentials.
- The project is executed from the `trading_bot/` directory.
- Futures trading permissions are enabled on the provided testnet credentials.
- The symbol passed to the CLI is a valid USDT-M Futures trading pair.
- Orders are submitted only after local validation succeeds.

## Technologies Used

- Python
- python-binance
- python-dotenv
- argparse
- logging

## Future Improvements

- Add Stop-Limit order support for more advanced risk controls.
- Add OCO order support for paired exit strategies.
- Build a web dashboard for order entry and trade monitoring.
- Add database persistence for order history and execution records.
- Track trade history and performance metrics over time.

## Conclusion

This project demonstrates a clean and maintainable implementation of a Binance Futures Testnet trading bot using Python. It applies modular design, input validation, structured logging, and error handling to provide a strong internship-ready foundation for automated futures order placement and future trading workflow enhancements.
