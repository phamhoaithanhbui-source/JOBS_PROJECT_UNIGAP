import os
import pandas as pd
from logger import get_logger

logger = get_logger()

def extract(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")

    logger.info(f"Reading file: {path}")
    return pd.read_csv(path, encoding="latin1", dtype=str)
