# Binance Futures Testnet Trading Bot

## Overview
A simplified Python trading bot that simulates placing orders on Binance Futures
Testnet with a clean CLI, validation, logging, and error handling.

## Setup
1. Python 3.x installed
2. Clone/download project
3. (Optional) Install dependencies:
   pip install -r requirements.txt

## Usage

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 50000

## Logging
All order requests and responses are logged in logs/bot.log.

## Note
Binance requires Intermediate Identity Verification (KYC) to generate Futures API keys.
Due to this restriction, a mock client is used to simulate Binance Futures Testnet
order placement while keeping the architecture production-ready.
## Bonus Feature
A STOP-LIMIT order type is implemented (mocked) to demonstrate extensibility
of the order placement logic and CLI without changing the core architecture.
