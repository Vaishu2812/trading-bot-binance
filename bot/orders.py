from bot.client import BinanceClient

class OrderService:
    def __init__(self, api_key, api_secret):
        self.client = BinanceClient(api_key, api_secret)

    def place_order(self, symbol, side, order_type, quantity, price=None):
        if order_type.upper() == "MARKET":
            return self.client.create_market_order(symbol, side, quantity)

        elif order_type.upper() == "LIMIT":
            return self.client.create_limit_order(symbol, side, quantity, price)

        else:
            raise ValueError("Unsupported order type")