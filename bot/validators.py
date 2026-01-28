def validate_order_inputs(order_type: str, price):
    order_type = order_type.upper()

    if order_type not in ("MARKET", "LIMIT"):
        raise ValueError("Invalid order type. Use MARKET or LIMIT.")

    if order_type == "LIMIT" and price is None:
        raise ValueError("Price is required for LIMIT orders.")
