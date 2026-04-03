import argparse
import logging
import traceback

from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

# setup logging
setup_logger()

print("🔥 CLI started")

# argparse setup
parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price", required=False)

args = parser.parse_args()

try:
    # validate input
    validate_order(args.side, args.type, args.quantity, args.price)

    print("\n📌 Order Request:")
    print(vars(args))

    # place order
    order = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("\n✅ Order Success:")
    print(f"Order ID: {order['orderId']}")
    print(f"Status: {order['status']}")
    print(f"Executed Qty: {order.get('executedQty')}")
    print(f"Avg Price: {order.get('avgPrice', 'N/A')}")

    logging.info(f"SUCCESS: {order}")

except Exception as e:
    print("\n❌ Order Failed:")
    traceback.print_exc()
    logging.error(f"ERROR: {str(e)}")