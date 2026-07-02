import os
from dotenv import load_dotenv
from pybit.unified_trading import HTTP
from bot.logging_config import logger

# Automatically load environment variables from a .env file if it exists
load_dotenv()

def get_bybit_client() -> HTTP:
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    if not api_key or not api_secret:
        logger.error("API_KEY and API_SECRET must be set in the environment variables.")
        raise ValueError("Missing API credentials. Please set API_KEY and API_SECRET.")

    try:
        # Initialize V5 HTTP Client for Bybit Testnet
        client = HTTP(
            testnet=True,
            api_key=api_key,
            api_secret=api_secret
        )
        
        # Simple call to ensure connectivity (get server time)
        client.get_server_time()
        logger.info("Successfully connected to Bybit Testnet.")
        return client

    except Exception as e:
        logger.error(f"Network or unknown error during initialization: {e}")
        raise
