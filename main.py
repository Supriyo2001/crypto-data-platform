from src.utils.logger import setup_logger
from src.ingestion.fetch_crypto import fetch_crypto_data
from src.transformation.process_data import process_data
from src.transformation.spark_process import spark_process


def main():
    logger = setup_logger()

    try:
        logger.info("========== PIPELINE STARTED ==========")

        fetch_crypto_data()
        logger.info("Ingestion completed")

        df = process_data()
        logger.info(f"Pandas completed. Rows: {len(df)}")

        spark_process()
        logger.info("Spark completed")

        logger.info("========== PIPELINE COMPLETED SUCCESSFULLY ==========")

    except Exception as e:
        logger.error("========== PIPELINE FAILED ==========", exc_info=True)
        raise


if __name__ == "__main__":
    main()