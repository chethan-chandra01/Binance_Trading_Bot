from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import setup_logger

# Connect to our custom flight recorder
logger = setup_logger()

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    """
    Executes a USDT-M Futures trade order using the authenticated Binance client.
    Captures structural parameters, submits requests, and logs responses securely.
    """
    # Build standard parameters required for all execution models
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": float(quantity)
    }
    
    # Apply structural parameters specialized for LIMIT orders
    if order_type.upper() == "LIMIT":
        if not price:
            error_msg = "Validation Failure: A target price is mandatory for LIMIT orders."
            logger.error(error_msg)
            return {"success": False, "error": error_msg}
        params["price"] = str(price)
        params["timeInForce"] = "GTC"  # Good 'Till Cancelled requirement

    # Audit Trail: Log the outgoing request payload exactly as requested
    logger.info(f"Outgoing Order Request Payload: {params}")

    try:
        # Route request explicitly to the USDT-M Futures execution engine
        response = client.futures_create_order(**params)
        
        # Audit Trail: Log the incoming structural JSON response payload
        logger.info(f"Incoming Order Response Payload: {response}")
        return {"success": True, "data": response}
        
    except BinanceAPIException as e:
        # Traps exchange rule errors (e.g., bad symbol name, leverage cap, low balance)
        error_msg = f"Binance Server Rejection (Code: {e.code}): {e.message}"
        logger.error(error_msg)
        return {"success": False, "error": error_msg}
        
    except BinanceRequestException as e:
        # Traps local connection failures or physical internet drops
        error_msg = f"Network Connection Interrupted: {str(e)}"
        logger.error(error_msg)
        return {"success": False, "error": error_msg}
        
    except Exception as e:
        # Catch-all container for unexpected codebase failures
        error_msg = f"System Execution Interruption: {str(e)}"
        logger.error(error_msg)
        return {"success": False, "error": error_msg}