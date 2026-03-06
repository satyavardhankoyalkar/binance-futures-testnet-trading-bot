# Binance Futures Testnet Trading Bot

A simplified Python trading bot that places **MARKET**, **LIMIT**, and **STOP_LIMIT** orders on **Binance Futures Testnet (USDT-M)** using a CLI interface.

This project was built as part of a **Python Developer technical assessment**.

---

# Features

* Place **MARKET**, **LIMIT**, and **STOP_LIMIT** orders
* Support for **BUY** and **SELL** sides
* CLI interface using `argparse`
* Input validation for order parameters
* Structured project architecture
* Logging of API requests, responses, and errors
* Exception handling for invalid inputs and API failures

---

# Supported Order Types

| Order Type | Description                                                         |
| ---------- | ------------------------------------------------------------------- |
| MARKET     | Executes immediately at current market price                        |
| LIMIT      | Executes when market reaches specified price                        |
| STOP_LIMIT | Triggers a limit order when stop price is reached *(Bonus Feature)* |

---

# Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance client wrapper
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging configuration
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── README.md
└── logs/
    └── bot.log
```

---

# Setup

## 1. Clone repository

```
git clone <your_repo_url>
cd trading_bot
```

## 2. Create virtual environment

```
python -m venv venv
```

Activate environment

Windows:

```
venv\Scripts\activate
```

Linux / Mac:

```
source venv/bin/activate
```

## 3. Install dependencies

```
pip install -r requirements.txt
```

---

# Binance Testnet API Setup

Create a `.env` file in the project root.

```
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

Generate your API credentials from:

https://testnet.binancefuture.com

---

# Usage

## Place Market Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

Example:

```
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.01
```

---

## Place Limit Order

```
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 50000
```

Example:

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000
```

---

## Place Stop Limit Order (Bonus)

```
python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.01 --price 70000
```

---

# Example Output

```
Order Request Summary
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.01}

Order Response
Order ID: 12660448745
Status: NEW
Executed Qty: 0.000
Avg Price: 0.00
```

---

# Logging

All API requests, responses, and errors are logged to:

```
logs/bot.log
```

This helps with debugging and monitoring trading activity.

---

# Error Handling

The application handles:

* Invalid CLI input
* Missing required parameters
* Binance API errors
* Network failures

---

# Future Improvements

* Stop-loss and take-profit orders
* Strategy-based trading (RSI / EMA crossover)
* WebSocket price streaming
* Position management module

---

# Requirements

```
python-binance
python-dotenv
```

Python version:

```
Python 3.x
```

---

# Author

Python Developer Technical Assessment Submission
