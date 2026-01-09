# 📈 Binance Futures Testnet Trading Bot (Python)

A command-line trading bot built in Python that interacts with the **Binance USDT-M Futures Testnet**.
The bot supports **Market**, **Limit**, and **Stop-Limit** orders, validates user input, enforces exchange constraints,
and logs all API interactions.

This project was developed as part of a **Python Developer hiring assignment**.

---

## 🚀 Features

### ✅ Core Features
- Binance USDT-M Futures Testnet integration
- Market and Limit orders
- Buy and Sell support
- Command-line interface (CLI)
- Minimum notional validation (≥ 100 USDT)
- Logging of API requests, responses, and errors
- Clean, modular project structure

### ⭐ Bonus Features
- Stop-Limit (Conditional) orders
- Client-side validation for stop/limit logic
- Robust handling of Binance API response formats

---

## 🧱 Project Structure

trading-bot/
├── bot/
│   ├── client.py
│   ├── orders.py
│   └── logger.py
├── cli/
│   └── main.py
├── config/
│   └── settings.py
├── logs/
│   └── bot.log
├── .env
├── requirements.txt
└── README.md

---

## 🛠️ Tech Stack
- Python 3.10+
- python-binance
- Binance Futures Testnet
- dotenv
- logging

---

## 🔐 Binance Testnet Setup

1. Register at https://testnet.binancefuture.com
2. Generate API Key & Secret (enable Futures trading)
3. Create a .env file:

API_KEY=your_testnet_api_key
API_SECRET=your_testnet_api_secret

⚠️ Never use real Binance mainnet keys.

---

## 📦 Installation

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

---

## ▶️ Running the Bot

Run from the project root:

python -m cli.main

---

## 🧪 Example Usage

Market Order:
- Symbol: BTCUSDT
- Side: BUY
- Quantity: 0.003

Limit Order:
- Price-based execution

Stop-Limit Order:
- Triggered using mark price
- Validated before submission

---

## 📊 Order Types

- Market
- Limit
- Stop-Limit (Conditional)

---

## 🧠 Design Decisions

- Modular architecture
- Client-side validation
- Robust error handling
- Exchange-aware constraints

---

## ⚠️ Testnet Notes

- Low liquidity is expected
- Orders may remain NEW
- Prices differ from mainnet

---

## 📬 Submission

Completed for the **Junior Python Developer – Crypto Trading Bot** assignment.

---

## 👤 Author

Sachin Krupaluke
