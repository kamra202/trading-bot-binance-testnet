import logging

def place_order(client, symbol, side, order_type, quantity, price=None, stop_price=None):
    logging.info(
        f"Order Request | {symbol} | {side} | {order_type} | "
        f"qty={quantity} | price={price} | stopPrice={stop_price}"
    )

    response = client.futures_create_order(
        symbol=symbol,
        side=side,
        type=order_type,
        quantity=quantity,
        price=price,
        stopPrice=stop_price
    )

    logging.info(f"Order Response | {response}")
    return response
