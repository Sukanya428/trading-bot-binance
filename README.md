# 🚀 Trading Bot - Binance Futures Testnet

## 📌 Overview

This is a CLI-based Python trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).
It demonstrates API integration, input validation, logging, and structured code design.

## ⚙️ Features

* Place MARKET and LIMIT orders
* Supports BUY and SELL
* CLI-based input using argparse
* Input validation with error handling
* Logging of API requests, responses, and errors
* Modular code structure (client, orders, validators, CLI)

## 🛠️ Tech Stack

* Python 3
* python-binance
* argparse
* logging

## 🔑 Setup Instructions

1. Clone the repository:
   git clone https://github.com/Sukanya428/trading-bot-binance.git
   cd trading-bot-binance
  
2. Install dependencies:

   pip install -r requirements.txt
   
3. Create a `.env` file:

   API_KEY=your_api_key
   API_SECRET=your_secret_key
   
## ▶️ Usage

### 🔹 Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

### 🔹 Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 70000

## 📊 Sample Output

* Order ID
* Status
* Executed Quantity
* Average Price

## 📁 Logs

Logs are stored in:

```
trading.log
```

## ⚠️ Notes

* Uses Binance Futures Testnet (not real trading)
* Minimum notional value (~100 USDT) required
* LIMIT orders may not execute immediately depending on market price

---

## 👩‍💻 Author

**Sukanya Rao**

