import logging
import os
from logging.handlers import RotatingFileHandler

def get_logger():
    log_dir = "/opt/etl/logs"
    os.makedirs(log_dir, exist_ok=True)  # 👈 DÒNG QUAN TRỌNG

    log_file = os.path.join(log_dir, "etl.log")

    logger = logging.getLogger("etl")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = RotatingFileHandler(
            log_file,
            maxBytes=5_000_000,
            backupCount=5
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
