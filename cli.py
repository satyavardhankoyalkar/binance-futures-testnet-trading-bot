import argparse
import os
from dotenv import load_dotenv

from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_side, validate_type
from bot.logging_config import setup_logger

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")


def main():

    setup_logger()

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, help="Order type: MARKET, LIMIT, STOP_LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT / STOP_LIMIT)")

    args = parser.parse_args()

    try:

        side = validate_side(args.side)
        order_type = validate_type(args.type)

        # price validation
        if order_type in ["LIMIT", "STOP_LIMIT"] and args.price is None:
            raise ValueError("LIMIT and STOP_LIMIT orders require --price")

        client = get_client(API_KEY, API_SECRET)

        print("\nOrder Request Summary")
        print("---------------------")
        print(vars(args))

        order = place_order(
            client,
            args.symbol,
            side,
            order_type,
            args.quantity,
            args.price
        )

        print("\nOrder Response")
        print("---------------------")

        if order:
            print("Order ID:", order.get("orderId"))
            print("Status:", order.get("status"))
            print("Executed Qty:", order.get("executedQty"))
            print("Avg Price:", order.get("avgPrice"))
        else:
            print("Order execution failed")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()