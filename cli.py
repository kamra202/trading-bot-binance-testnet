import argparse
from bot.client import MockBinanceClient
from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

# Setup logging
setup_logger()

# CLI argument parser
parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot (Mock)"
)

parser.add_argument(
    "--symbol",
    required=True,
    help="Trading symbol, e.g. BTCUSDT"
)

parser.add_argument(
    "--side",
    choices=["BUY", "SELL"],
    required=True,
    help="Order side"
)

parser.add_argument(
    "--type",
    choices=["MARKET", "LIMIT", "STOP_LIMIT"],
    required=True,
    help="Order type"
)

parser.add_argument(
    "--quantity",
    type=float,
    required=True,
    help="Order quantity"
)

parser.add_argument(
    "--price",
    type=float,
    help="Limit price (required for LIMIT and STOP_LIMIT)"
)

parser.add_argument(
    "--stop-price",
    type=float,
    help="Stop price (required for STOP_LIMIT)"
)

args = parser.parse_args()

try:
    # Validate input
    validate_order(args.type, args.price, args.stop_price)

    # Initialize mock client
    client = MockBinanceClient()

    # Place order
    response = place_order(
        client=client,
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price,
        stop_price=args.stop_price
    )

    # Output
    print("\n✅ Order Placed Successfully")
    print("Order ID:", response.get("orderId"))
    print("Symbol:", response.get("symbol"))
    print("Side:", response.get("side"))
    print("Type:", response.get("type"))
    print("Status:", response.get("status"))
    print("Executed Qty:", response.get("executedQty"))
    print("Avg Price:", response.get("avgPrice"))
    if args.type == "STOP_LIMIT":
        print("Stop Price:", response.get("stopPrice"))

except Exception as e:
    print("\n❌ Error:", e)
