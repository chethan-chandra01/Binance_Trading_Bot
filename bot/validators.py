def validate_order_inputs(symbol, side, order_type, quantity, price=None):
    """
    Validates user terminal inputs locally before triggering network requests.
    Returns a tuple: (is_valid: bool, error_message: str or None)
    """
    # 1. Validate Symbol presence
    if not symbol or not isinstance(symbol, str):
        return False, "Validation Error: Trading symbol must be a valid text string (e.g., BTCUSDT)."
    
    # 2. Validate Side constraints
    if side.upper() not in ["BUY", "SELL"]:
        return False, f"Validation Error: Invalid side '{side}'. Options are strictly 'BUY' or 'SELL'."
        
    # 3. Validate Order Type constraints
    if order_type.upper() not in ["MARKET", "LIMIT"]:
        return False, f"Validation Error: Invalid order type '{order_type}'. Options are 'MARKET' or 'LIMIT'."
        
    # 4. Validate Quantity numeric constraints
    try:
        qty_float = float(quantity)
        if qty_float <= 0:
            return False, "Validation Error: Quantity must be a positive number greater than zero."
    except (ValueError, TypeError):
        return False, f"Validation Error: Quantity '{quantity}' must be a valid numerical value."
        
    # 5. Validate Price constraints specifically for LIMIT orders
    if order_type.upper() == "LIMIT":
        if price is None or str(price).strip() == "":
            return False, "Validation Error: A numeric target 'price' is mandatory for LIMIT orders."
        try:
            price_float = float(price)
            if price_float <= 0:
                return False, "Validation Error: Target price must be a positive number greater than zero."
        except (ValueError, TypeError):
            return False, f"Validation Error: Target price '{price}' must be a valid numerical value."
            
    # Everything checks out perfectly
    return True, None