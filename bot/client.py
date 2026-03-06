from binance.client import Client
import logging


def get_client(api_key, api_secret):

    client = Client(api_key, api_secret)

    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    logging.info("Connected to Binance Futures Testnet")

    return client