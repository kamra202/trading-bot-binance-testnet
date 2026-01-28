def validate_order(order_type, price, stop_price=None):
    if order_type == "LIMIT" and price is None:
        raise ValueError("LIMIT order requires price")

    if order_type == "STOP_LIMIT":
        if price is None or stop_price is None:
            raise ValueError("STOP_LIMIT requires both price and stop_price")
