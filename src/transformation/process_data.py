import os
import pandas as pd

from src.utils.logger import setup_logger
from src.utils.db import get_engine

logger = setup_logger()


def load_raw_data():
    try:
        logger.info("Loading latest raw file")

        folder_path = "data/raw"
        files = [f for f in os.listdir(folder_path) if f.endswith(".csv")]

        if not files:
            raise Exception("No raw files found")

        latest_file = max(files)
        file_path = os.path.join(folder_path, latest_file)

        logger.info(f"Reading file: {file_path}")

        df = pd.read_csv(file_path)

        return df

    except Exception as e:
        logger.error(f"Error loading raw data: {str(e)}", exc_info=True)
        raise


def transform_data(df):
    try:
        logger.info("Starting Pandas transformation")

        df = df[
            [
                "id",
                "symbol",
                "name",
                "current_price",
                "market_cap",
                "total_volume",
                "high_24h",
                "low_24h",
                "price_change_percentage_24h",
                "last_updated",
            ]
        ]

        df.columns = [
            "coin_id",
            "symbol",
            "name",
            "price",
            "market_cap",
            "volume",
            "high_24h",
            "low_24h",
            "price_change_24h",
            "last_updated",
        ]

        df["last_updated"] = pd.to_datetime(df["last_updated"])

        df = df.dropna()

        logger.info(f"Transformation complete. Rows: {len(df)}")

        return df

    except Exception as e:
        logger.error(f"Error in transformation: {str(e)}", exc_info=True)
        raise


def save_to_db(df):
    try:
        logger.info("Saving data to PostgreSQL")

        engine = get_engine()

        df.to_sql(
            name="crypto_prices",
            con=engine,
            if_exists="append",
            index=False
        )

        logger.info("Data saved to PostgreSQL")

    except Exception as e:
        logger.error(f"Error saving to DB: {str(e)}", exc_info=True)
        raise


def process_data():
    try:
        logger.info("Pandas pipeline started")

        df_raw = load_raw_data()
        df = transform_data(df_raw)
        save_to_db(df)

        logger.info("Pandas pipeline completed")

        return df

    except Exception as e:
        logger.error(f"Pandas pipeline failed: {str(e)}", exc_info=True)
        raise