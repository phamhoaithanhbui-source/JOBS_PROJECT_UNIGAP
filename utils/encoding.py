import pandas as pd
import numpy as np
import re
from sqlalchemy import create_engine

def fix_vietnamese_encoding(x):
    if x is None or pd.isna(x) or not isinstance(x, str):
        return x
    try:
        return x.encode("latin1").decode("utf-8")
    except:
        return x
