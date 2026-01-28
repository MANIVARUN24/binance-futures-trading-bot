import os
from binance.client import Client

class BinanceFuturesClient:
    def __init__(self, logger):
        self.logger = logger

        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            self.logger.warning(
                "API keys not found. Client initialized in testnet-ready mode."
            )
            self.client = None
            return

        self.client = Client(self.api_key, self.api_secret)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

        self.logger.info("Binance Futures Testnet client initialized")

    def is_ready(self):
        return self.client is not None

    def ping(self):
        if not self.client:
            raise RuntimeError("Client not authenticated (missing API keys)")
        return self.client.futures_ping()
