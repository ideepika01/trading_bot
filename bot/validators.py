import re


def validate_symbol(symbol):
    """validates symbol format (simple alphanumeric check)."""
    if not symbol or not re.match(r"^[A-Z0-9]+$", symbol):
        raise ValueError(
            f"Invalid symbol: {symbol}. Must be alphanumeric (e.g., BTCUSDT)."
        )
    return symbol.upper()


def validate_side(side):
    """validates order side (BUY or SELL)."""
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side: {side}. Must be BUY or SELL.")
    return side


def validate_order_type(order_type):
    """validates order type (MARKET or LIMIT)."""
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type: {order_type}. Must be MARKET or LIMIT.")
    return order_type


def validate_quantity(qty):
    """validates quantity (must be positive)."""
    try:
        qty = float(qty)
        if qty <= 0:
            raise ValueError("Quantity must be positive.")
        return qty
    except ValueError:
        raise ValueError(f"Invalid quantity: {qty}. Must be a number.")


def validate_price(price):
    """validates price (must be positive)."""
    try:
        price = float(price)
        if price <= 0:
            raise ValueError("Price must be positive.")
        return price
    except ValueError:
        raise ValueError(f"Invalid price: {price}. Must be a number.")
