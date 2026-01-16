import logging
from logging.handlers import RotatingFileHandler
import os

def get_logger():
    logger = logging.getLogger("etl_logger")
    logger.setLevel(logging.INFO)

    # TỰ ĐỘNG TẠO THƯ MỤC logs/
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    log_path = os.path.join(log_dir, "etl.log")

    handler = RotatingFileHandler(
        log_path,
        maxBytes=5 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)

    # tránh add handler trùng
    if not logger.handlers:
        logger.addHandler(handler)

    return logger
