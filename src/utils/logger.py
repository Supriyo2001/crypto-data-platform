import logging
import os

def setup_logger():
    logger = logging.getLogger("pipeline_logger")
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    os.makedirs("logs", exist_ok=True)

    # File handler
    file_handler = logging.FileHandler("logs/pipeline.log")
    file_handler.setLevel(logging.INFO)

    # Console handler (important for cron)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger