# Binance Futures Trading Bot (Testnet)

## 📌 Overview

This is a CLI-based Python trading bot that allows users to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

The application is designed with a clean and modular structure, including proper input validation, logging, and error handling.

---

## 🚀 Features

* Place MARKET orders
* Place LIMIT orders
* Supports BUY and SELL operations
* Command-line interface (CLI) using argparse
* Input validation for all parameters
* Logging of API requests, responses, and errors
* Structured and modular code design

---

## 🛠️ Tech Stack

* Python 3.x
* python-binance
* argparse
* logging

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-link>
cd trading_bot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment (Windows)

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 API Setup

1. Go to Binance Futures Testnet
   https://testnet.binancefuture.com

2. Create an account and generate API keys

3. Set environment variables:

```bash
set BINANCE_API_KEY=your_api_key
set BINANCE_API_SECRET=your_api_secret
```

---

## ▶️ How to Run

### ✅ MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### ✅ LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 80000
```

---

## 📌 Sample Output

```
📌 Order Request Summary
----------------------------
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001

✅ Order Placed Successfully!
----------------------------
Order ID     : 13036437370
Status       : NEW
Executed Qty : 0.0000
Avg Price    : 0.00
```

---

## 📄 Logging

All logs are stored in:

```
bot.log
```

Logs include:

* API request details
* API responses
* Errors and exceptions

---

## 📂 Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
```

---

## ⚠️ Assumptions

* Binance Futures Testnet is used (not real trading)
* API keys are valid
* Internet connection is stable

---

## 🔒 Security Note

API keys should not be hardcoded.
Use environment variables for better security.

---

## 👨‍💻 Author

Developed as part of a technical assignment.
