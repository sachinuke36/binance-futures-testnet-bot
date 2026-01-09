from binance import Client
from config.settings import API_KEY, SECRET_KEY

class BinanceClient:
    def __init__(self):
        self.client = Client(
            API_KEY,
            SECRET_KEY,
            testnet=True
        )
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

