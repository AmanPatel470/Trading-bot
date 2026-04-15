from binance.client import Client
import logging
import os

class BinanceClient:
    def __init__(self, api_key, api_secret, testnet=True):
        self.logger = logging.getLogger(__name__)
        self.client = Client(api_key, api_secret, testnet=testnet)
        if testnet:
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com'
            
    def place_order(self, **kwargs):
        try:
            response = self.client.futures_create_order(**kwargs)
            self.logger.info(f"Order placed: {response}")
            return response
        except Exception as e:
            self.logger.error(f"Error placing order: {e}")
            raise
