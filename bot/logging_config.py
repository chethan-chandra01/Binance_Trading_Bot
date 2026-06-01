import logging
import os

def setup_logger():
    """
    Configures and returns a structured logger that writes execution logs 
    to a persistent file, while keeping console outputs clean.
    """
    logger = logging.getLogger("trading_bot")
    
    # If the logger is already configured, don't add handlers again
    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    # Define a clean, professional log format
    # Timestamp - Log Level - [File name:Line number] - The message
    log_format = logging.Formatter(
        "%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
    )

    # 1. File Handler: Captures deep details (requests, responses, errors) to a file
    log_filename = "bot.log"
    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(log_format)
    logger.addHandler(file_handler)

    # Prevent logs from bubbling up and double-printing to the root console logger
    logger.propagate = False

    return logger