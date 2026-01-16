import pandas as pd
import numpy as np
import re
from sqlalchemy import create_engine

# =====================================================
# HELPER: reorder cột an toàn (KHÔNG BAO GIỜ TRÙNG)
# =====================================================
def reorder_after(df, base_col, new_cols):
    """
    Đặt new_cols ngay sau base_col, đảm bảo không trùng tên cột
    """
    # loại bỏ new_cols nếu đã tồn tại
    cols = [c for c in df.columns if c not in new_cols]
    idx = cols.index(base_col)
    final_cols = cols[:idx + 1] + new_cols + cols[idx + 1:]
    return df[final_cols]