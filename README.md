# Binance Futures Testnet Trading Bot

A simplified Python trading bot for placing Market and Limit orders on the Binance Futures Testnet (USDT-M).

## Features
- Place **MARKET** and **LIMIT** orders.
- Supports **BUY** (Long) and **SELL** (Short) sides.
- Validates user input before sending requests.
- Logs all activities to console (INFO) and `trading_bot.log` (DEBUG).
- Secure credential management via `.env` file.

## Prerequisites
- Python 3.8+
- A Binance Futures Testnet Account: [Register Here](https://testnet.binancefuture.com/en/Register.html)
- API Key and Secret Key from the Testnet.

## Setup

1. **Clone/Download the Repository**
   ```bash
   cd trading_bot
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**
   Create a `.env` file in the `trading_bot/` directory with your credentials:
   ```env
   BINANCE_TESTNET_API_KEY=your_api_key_here
   BINANCE_TESTNET_SECRET_KEY=your_secret_key_here
   ```

## Usage

Run the bot using the `cli.py` script. The bot accepts arguments for symbol, side, type, quantity, and price.

### Arguments
- `--symbol`: Trading pair (e.g., `BTCUSDT`)
- `--side`: `BUY` or `SELL`
- `--type`: `MARKET` or `LIMIT`
- `--qty`: Quantity to trade (e.g., `0.001`)
- `--price`: Order price (Required for `LIMIT` orders)

### Examples

**1. Place a MARKET Buy Order**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

**2. Place a LIMIT Sell Order**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 50000
```

## Logging
- Logs are saved to `trading_bot.log` in the same directory.
- Console output shows a summary of the order and the result.

## Structure
- `bot/client.py`: Handles API authentication and requests.
- `bot/orders.py`: logical layer for order management.
- `bot/validators.py`: Input validation functions.
- `bot/logging_config.py`: Logging setup.
- `cli.py`: Main entry point.
