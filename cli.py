import argparse
import os
import logging
from bot.orders import OrderService
from bot.validators import validate_order
from bot.logging_config import setup_logger

#  Replace with your keys


API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")
#API_KEY = "P1y1MvzWsjZrcuuUsyT6G6y0bBQrIISrTkxw3Gjq0PtnOLBdx0hSZjo398nDZhMS"
#API_SECRET = "8DSFWT2P1TVolu6t1ap17UrxSaLwZY5AORPejVgbPO5CrIqd6dgHEaFgxMLEZg5J"


def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Required for LIMIT")

    args = parser.parse_args()

    try:
        #  Validate input
        validate_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n Order Request Summary")
        print("----------------------------")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")
        if args.price:
            print(f"Price    : {args.price}")

        service = OrderService(API_KEY, API_SECRET)

        response = service.place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n Order Placed Successfully!")
        print("----------------------------")

        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        print(f"Avg Price    : {response.get('avgPrice')}")
        logging.info(f"Order Success: {response}")

    except Exception as e:
        print("\n Error:", str(e))
        logging.error(f"Error: {str(e)}")


if __name__ == "__main__":
    main()