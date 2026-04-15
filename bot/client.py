from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
import logging


class BinanceClient:
    def __init__(self, api_key, api_secret):
        try:
            # Enable testnet properly
            self.client = Client(
                api_key,
                api_secret,
                testnet=True
            )
            logging.info("Binance Client initialized successfully (Testnet)")

        except Exception as e:
            logging.error(f"Error initializing Binance client: {str(e)}")
            raise

    #  MARKET ORDER
    def create_market_order(self, symbol, side, quantity):
        try:
            logging.info(f"Placing MARKET order: {symbol} {side} {quantity}")

            response = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type="MARKET",
                quantity=quantity
            )

            logging.info(f"Market Order Response: {response}")
            return response

        except BinanceAPIException as e:
            logging.error(f"Binance API Error: {e.message}")
            raise

        except BinanceOrderException as e:
            logging.error(f"Order Error: {e.message}")
            raise

        except Exception as e:
            logging.error(f"Unexpected Error: {str(e)}")
            raise

    #  LIMIT ORDER
    def create_limit_order(self, symbol, side, quantity, price):
        try:
            logging.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")

            response = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type="LIMIT",
                quantity=quantity,
                price=str(price),
                timeInForce="GTC"
            )

            logging.info(f"Limit Order Response: {response}")
            return response

        except BinanceAPIException as e:
            logging.error(f"Binance API Error: {e.message}")
            raise

        except BinanceOrderException as e:
            logging.error(f"Order Error: {e.message}")
            raise

        except Exception as e:
            logging.error(f"Unexpected Error: {str(e)}")
            raise