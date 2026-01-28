import argparse
import sys

from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.logging_config import setup_logger


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    log_file = "logs/market_order.log" if args.type == "MARKET" else "logs/limit_order.log"
    logger = setup_logger(log_file)

    logger.info("CLI started")
    logger.info(f"Order request: {vars(args)}")

    print("\n📌 Order Request Summary")
    for k, v in vars(args).items():
        print(f"{k}: {v}")

    try:
        client = BinanceFuturesClient(logger)

        order = place_order(
            client=client,
            logger=logger,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        print("\n✅ Order Placed Successfully")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Qty: {order.get('executedQty')}")

        logger.info("Order placed successfully")

    except Exception as e:
        print("\n❌ Order Failed")
        print(str(e))
        logger.error(f"Order failed: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
