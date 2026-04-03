def validate_order(side, order_type, quantity, price=None):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    if float(quantity) <= 0:
        raise ValueError("Quantity must be > 0")

    if order_type == "LIMIT" and (price is None or float(price) <= 0):
        raise ValueError("Valid price required for LIMIT order")