import numpy as np
import pandas as pd
import re
from utils.reorder import reorder_after

# =====================================================
# ADDRESS → CITY / DISTRICT
# =====================================================
def add_city_district(df, address_col="address"):
    def parse_address(addr):
        if addr is None or pd.isna(addr) or not isinstance(addr, str):
            return [np.nan, np.nan]

        addr = addr.strip()
        if addr.lower() in {"toàn quốc", "nuoc ngoai", "nước ngoài"}:
            return [np.nan, addr]

        parts = [p.strip() for p in addr.split(",")]

        district = parts[0]
        city = parts[1] if len(parts) > 1 else np.nan

        return [district, city]

    for c in ["district", "city"]:
        if c in df.columns:
            df = df.drop(columns=c)

    df[["district", "city"]] = (
        df[address_col].apply(parse_address).apply(pd.Series)
    )
    return reorder_after(df, address_col, ["district", "city"])