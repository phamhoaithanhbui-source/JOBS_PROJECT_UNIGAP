from sqlalchemy import create_engine
from config import POSTGRES_URI
from logger import get_logger

logger = get_logger()

def load_postgres(df, table_name):
    engine = create_engine(POSTGRES_URI)

    logger.info(f"Loading {len(df)} rows into {table_name}")

    df.to_sql(
        table_name,
        engine,
        if_exists="append",
        index=False,
        chunksize=1000,
        method="multi"
    )

    engine.dispose()