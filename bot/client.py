import os
from dotenv import load_dotenv
from binance.client import Client
from bot.logging_config import setup_logger

# Initialize our custom logging engine
logger = setup_logger()

def get_binance_client():
    """
    Loads API keys from the local environment and initializes a signed 
    Binance client configured strictly for the Futures Testnet.
    """
    # Load environment variables from the root .env file
    load_dotenv()
    
    api_key = os.getenv("BINANCE_API_KEY")
    secret_key = os.getenv("BINANCE_SECRET_KEY")
    
    # Pre-flight check: Make sure keys aren't empty or missing
    if not api_key or not secret_key:
        error_msg = "Binance API keys are missing. Please verify your .env file is set up correctly."
        logger.error(error_msg)
        raise ValueError(error_msg)
    
    try:
        # Instantiate the official client wrapper and point it to the Testnet
        client = Client(api_key, secret_key, testnet=True)
        
        # Log successful setup to our bot.log file
        logger.info("Binance Client successfully initialized targeting Futures Testnet.")
        return client
        
    except Exception as e:
        logger.error(f"Critical error initializing the Binance Client connection: {str(e)}")
        raise e