import requests
import time
import hmac
import hashlib
import logging
import os
from urllib.parse import urlencode

logger = logging.getLogger(__name__)


class BinanceClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key, secret_key):
        self.api_key = api_key
        self.secret_key = secret_key
        if not self.api_key or not self.secret_key:
            raise ValueError("API Key and Secret Key are required.")

    def _get_headers(self):
        return {"X-MBX-APIKEY": self.api_key}

    def _sign_request(self, params):
        query_string = urlencode(params)
        signature = hmac.new(
            self.secret_key.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        return f"{query_string}&signature={signature}"

    def post_order(
        self, symbol, side, order_type, quantity, price=None, time_in_force="GTC"
    ):
        endpoint = "/fapi/v1/order"
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": int(time.time() * 1000),
        }

        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders.")
            params["price"] = price
            params["timeInForce"] = time_in_force

        query_string_with_signature = self._sign_request(params)
        url = f"{self.BASE_URL}{endpoint}?{query_string_with_signature}"

        logger.info(
            f"Sending order request: {symbol} {side} {order_type} qty={quantity} price={price}"
        )
        try:
            response = requests.post(url, headers=self._get_headers())
            response.raise_for_status()
            data = response.json()
            logger.info(f"Order successful: {data}")
            return data
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP Error: {e.response.text}")
            raise RuntimeError(f"API Error: {e.response.text}")
        except Exception as e:
            logger.error(f"Request Error: {str(e)}")
            raise

    def get_account_info(self):
        """Optional: Check account balances."""
        endpoint = "/fapi/v2/balance"
        params = {"timestamp": int(time.time() * 1000)}
        query_string_with_signature = self._sign_request(params)
        url = f"{self.BASE_URL}{endpoint}?{query_string_with_signature}"

        try:
            response = requests.get(url, headers=self._get_headers())
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching balance: {str(e)}")
            return None
