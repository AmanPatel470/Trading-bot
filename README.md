# Binance Futures Testnet Trading Bot

## Overview

This is a Python-based trading bot that places Market and Limit orders on Binance Futures Testnet (USDT-M).

It uses:

* Binance Futures API
* Click (CLI interface)
* Logging for tracking orders and errors

---

## Setup

### 1. Clone the repository

```
git clone <your-repo-link>
cd trading_bot
```

### 2. Create `.env` file

```
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_secret_key
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

## How to Run

```
python cli.py
```

---

## Example Usage

### Market Order

```
Symbol: BTCUSDT
Side: BUY
Order Type: MARKET
Quantity: 0.001
```

### Limit Order

```
Symbol: BTCUSDT
Side: SELL
Order Type: LIMIT
Quantity: 0.001
Price: 80000
```

---

## Features

* Place Market and Limit orders
* Supports BUY and SELL
* CLI-based input using Click
* Input validation
* Logging of orders and errors
* Modular code structure

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
├── cli.py
├── requirements.txt
└── README.md
```

---

## Notes

* Uses Binance Futures Testnet (no real money)
* Ensure system time is synced to avoid API errors
