import requests
import json
import os
from datetime import datetime
from dotenv import load_dotenv

from src.utils.logger import setup_logger

# Load .env correctly (important for cron)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
load_dotenv(os.path.join(BASE_DIR, ".env"))

logger = setup_logger()


def fetch_crypto_data():
    try:
        logger.info("Fetching crypto data from API")

        API_URL = os.getenv("API_URL")

        params = {
            "vs_currency": "usd",
            "order": "market_cap_desc",
            "per_page": 50,
            "page": 1
        }

        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        os.makedirs("data/raw", exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = f"data/raw/crypto_{timestamp}.csv"

        # Save as CSV
        import pandas as pd
        df = pd.DataFrame(data)
        df.to_csv(file_path, index=False)

        logger.info(f"Data saved to {file_path}")

    except Exception as e:
        logger.error(f"Error fetching data: {str(e)}", exc_info=True)
        raise