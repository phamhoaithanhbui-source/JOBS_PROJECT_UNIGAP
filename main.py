from extract import extract
from transform.validate import validate_schema
from transform.salary import add_salary_columns
from transform.address import add_city_district
from transform.job_group import group_job_title
from utils.encoding import fix_vietnamese_encoding
from load import load_postgres
from config import DATA_PATH
from logger import get_logger
import numpy as np
import pandas as pd
import re
import matplotlib.pyplot as plt

logger = get_logger()

def run_etl():
    logger.info("ETL JOB START")

    df = extract(DATA_PATH)

    for col in ["salary", "address", "job_title","time","company"]:
        if col in df.columns:
            df[col] = df[col].apply(fix_vietnamese_encoding)

    df = df.loc[:, ~df.columns.duplicated()]
    validate_schema(df)

    df = add_salary_columns(df)
    df = add_city_district(df)
    df = group_job_title(df)



    load_postgres(df, "jobs_clean")

    logger.info("ETL JOB SUCCESS")

if __name__ == "__main__":
    run_etl()
