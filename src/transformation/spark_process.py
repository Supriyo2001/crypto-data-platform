import os
from pyspark.sql import SparkSession

from src.utils.logger import setup_logger

logger = setup_logger()


def spark_process():
    try:
        logger.info("Starting Spark processing")

        spark = SparkSession.builder \
            .appName("CryptoPipeline") \
            .getOrCreate()

        spark.sparkContext.setLogLevel("ERROR")

        folder_path = "data/raw"
        files = [f for f in os.listdir(folder_path) if f.endswith(".csv")]

        if not files:
            raise Exception("No raw files found for Spark")

        latest_file = max(files)
        file_path = os.path.join(folder_path, latest_file)

        logger.info(f"Spark reading file: {file_path}")

        df = spark.read.csv(file_path, header=True, inferSchema=True)

        df = df.dropna()

        output_path = "data/processed/spark_output"

        df.write.mode("overwrite").csv(output_path, header=True)

        logger.info("Spark processing completed")

        spark.stop()

    except Exception as e:
        logger.error(f"Spark processing failed: {str(e)}", exc_info=True)
        raise