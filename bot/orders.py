from binance.enums import (
    ORDER_TYPE_MARKET,
    ORDER_TYPE_LIMIT,
    TIME_IN_FORCE_GTC
)
from binance.exceptions import BinanceAPIException
from bot.validators import validate_order_inputs


def place_order(
    client,
    logger,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None
):
    """
    Place MARKET or LIMIT order on Binance Futures Testnet.
    """

    validate_order_inputs(order_type, price)

    if not client.is_ready():
        raise RuntimeError("Binance client not authenticated (missing API keys)")

    try:
        logger.info(
            f"Placing order | symbol={symbol} side={side} "
            f"type={order_type} qty={quantity} price={price}"
        )

        if order_type.upper() == "MARKET":
            order = client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity
            )

        elif order_type.upper() == "LIMIT":
            order = client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC
            )

        logger.info(f"Order response: {order}")
        return order

    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e.message}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise
