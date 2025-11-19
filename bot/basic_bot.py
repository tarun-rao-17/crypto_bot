from .utils import setup_logger
from binance.client import Client
from binance.exceptions import BinanceAPIException

class BasicBot:
    def __init__(self,api_key,api_secret,testnet=True):
        self.logger=setup_logger()

        if testnet:
            self.client=Client(api_key,api_secret,testnet=True)
            self.client.FUTURES_URL="https://testnet.binancefuture.com"
        else:
            self.client=Client(api_key,api_secret)
        self.logger.info("Binance Client initialized testnet=%s",testnet)
    def place_market_order(self,symbol,side,quantity):
        try:
            order=self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            self.logger.info("Market order placed: %s",order)
            return order

        except BinanceAPIException as e:
            self.logger.error("Error placing market order: %s",e)
            return {"error":str(e)}
    def place_limit_order(self,symbol,side,quantity,price):
        try:
            order=self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )
            self.logger.info("Limit order placed: %s",order)
            return order

        except BinanceAPIException as e:
            self.logger.error("Error placing limit order: %s",e)
            return {"error":str(e)}    
    