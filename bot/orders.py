import logging
from .client import BinanceClient
from .validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)

logger = logging.getLogger(__name__)


class OrderManager:
    def __init__(self, client: BinanceClient):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            # 1. Validate inputs
            symbol = validate_symbol(symbol)
            side = validate_side(side)
            order_type = validate_order_type(order_type)
            quantity = validate_quantity(quantity)

            if order_type == "LIMIT":
                price = validate_price(price)

            logger.info(
                f"Preparing to place order: {side} {quantity} {symbol} @ {order_type} {price if price else ''}"
            )

            # 2. Call Client
            response = self.client.post_order(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price,
            )

            return response

        except ValueError as e:
            logger.error(f"Validation Error: {e}")
            raise
        except Exception as e:
            logger.error(f"Order Placement Failed: {e}")
            raise
