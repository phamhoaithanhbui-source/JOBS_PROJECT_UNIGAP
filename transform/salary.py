import numpy as np
import pandas as pd
import re
from utils.reorder import reorder_after


def add_salary_columns(df, salary_col="salary"):

    def parse_salary(s):
        if s is None or pd.isna(s) or not isinstance(s, str):
            return [np.nan, np.nan, np.nan]

        s = s.lower().strip()

        if "thỏa thuận" in s or "thoả thuận" in s:
            return [np.nan, np.nan, "NEGOTIABLE"]

        unit = "USD" if ("usd" in s or "$" in s) else "VND"
        nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", s)]

        if s.startswith("trên") and nums:
            return [nums[0], np.nan, unit]
        if s.startswith("tới") and nums:
            return [0, nums[0], unit]
        if len(nums) == 2:
            return [nums[0], nums[1], unit]

        return [np.nan, np.nan, unit]

    # xóa cột cũ nếu có
    for c in ["min_salary", "max_salary", "salary_unit"]:
        if c in df.columns:
            df = df.drop(columns=c)

    df[["min_salary", "max_salary", "salary_unit"]] = (
        df[salary_col].apply(parse_salary).apply(pd.Series)
    )

    return reorder_after(df, salary_col, ["min_salary", "max_salary", "salary_unit"])