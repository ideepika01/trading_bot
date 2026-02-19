import argparse
import sys
import os
import logging
from dotenv import load_dotenv
from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.logging_config import setup_logging

# Load environment variables
load_dotenv()


def main():
    # Setup logging
    logger = setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument(
        "--symbol", type=str, required=True, help="Trading Pair Symbol (e.g., BTCUSDT)"
    )
    parser.add_argument(
        "--side", type=str, required=True, choices=["BUY", "SELL"], help="Order Side"
    )
    parser.add_argument(
        "--type",
        type=str,
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order Type",
    )
    parser.add_argument("--qty", type=float, required=True, help="Quantity to trade")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    secret_key = os.getenv("BINANCE_TESTNET_SECRET_KEY")

    if not api_key or not secret_key:
        logger.error(
            "Missing API credentials. Please set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_SECRET_KEY in .env file."
        )
        print("Error: Missing API credentials in .env file.")
        sys.exit(1)

    try:
        client = BinanceClient(api_key, secret_key)
        manager = OrderManager(client)

        print(f"\n--- Order Request Summary ---")
        print(f"Symbol: {args.symbol}")
        print(f"Side:   {args.side}")
        print(f"Type:   {args.type}")
        print(f"Qty:    {args.qty}")
        if args.price:
            print(f"Price:  {args.price}")
        print("-----------------------------\n")

        response = manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.qty,
            price=args.price,
        )

        print("\nSUCCESS: Order Placed Successfully!")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status:   {response.get('status')}")
        print(f"Avg Price: {response.get('avgPrice', 'N/A')}")
        print(f"Executed Qty: {response.get('executedQty', '0')}")

    except ValueError as e:
        print(f"\nERROR: Validation Failed - {e}")
        sys.exit(1)
    except RuntimeError as e:
        print(f"\nERROR: API Request Failed - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nERROR: An unexpected error occurred - {e}")
        # log is already written by OrderManager/Client
        sys.exit(1)


if __name__ == "__main__":
    main()
