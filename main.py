from extract import extract
from transform.validate import validate_schema
from transform.salary import add_salary_columns
from transform.address import add_city_district
from transform.job_group import group_job_title
from utils.encoding import fix_vietnamese_encoding
from load import load_postgres
from config import DATA_PATH
from logger import get_logger

import pandas as pd

logger = get_logger()


def run_etl():
    logger.info("========== ETL JOB START ==========")

    # 1. EXTRACT
    logger.info("Extracting data from CSV")
    df = extract(DATA_PATH)

    # 2. FIX ENCODING
    logger.info("Fixing Vietnamese encoding")
    for col in ["salary", "address", "job_title", "time", "company"]:
        if col in df.columns:
            df[col] = df[col].apply(fix_vietnamese_encoding)

    # 3. DEFENSIVE: remove duplicated columns
    df = df.loc[:, ~df.columns.duplicated()]

    # 4. VALIDATE SCHEMA
    logger.info("Validating schema")
    validate_schema(df)

    # 5. TRANSFORM
    logger.info("Transforming salary")
    df = add_salary_columns(df)

    logger.info("Transforming address")
    df = add_city_district(df)

    logger.info("Grouping job titles")
    df = group_job_title(df)

    # 6. LOAD
    logger.info("Loading data into Postgres")
    load_postgres(df, "jobs_clean")

    logger.info("========== ETL JOB SUCCESS ==========")


if __name__ == "__main__":
    run_etl()
