from config import REQUIRED_COLS

def validate_schema(df):
    missing = REQUIRED_COLS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")